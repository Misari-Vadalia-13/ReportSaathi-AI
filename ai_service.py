"""Gemini API document extraction and optional definition service for ReportSaathi AI.

Uses the official google-genai SDK (`client.models.generate_content`).
All document contents are treated as untrusted data. Never logs report
contents, extracted patient information, or API keys.
"""

import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional

from google import genai
from google.genai import types
from pydantic import BaseModel

from analyzer import parse_number, parse_reference_range

PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"
GEMINI_EXTRACT_TIMEOUT_MS = 22000  # 22s per attempt; fits within 48s overall deadline < 60s Vercel limit
GEMINI_EXTRACT_DEADLINE_SECONDS = 48.0
GEMINI_DEF_TIMEOUT_MS = 7000
MAX_UNKNOWN_DEF_LOOKUPS = 5
UNKNOWN_DEF_BUDGET_SECONDS = 8.0

# Strict allowlist for optional unknown-test definition lookup
_TEST_NAME_ALLOWLIST_RE = re.compile(r"^[A-Za-z0-9\s\-\(\)/,+%]{2,60}$")
_SUSPICIOUS_INPUT_RE = re.compile(
    r"(ignore|instruction|system|prompt|script|http|www\.|select\s+|drop\s+)",
    re.IGNORECASE,
)
_UNSAFE_OUTPUT_RE = re.compile(
    r"(http://|https://|www\.|you should|you must|you have|your doctor|"
    r"consult|diagnos|prescrib|treat(?:ment|ing)|medicat|take\s+|stop\s+)",
    re.IGNORECASE,
)


class AIServiceError(Exception):
    """User-friendly error raised when AI extraction cannot complete."""

    def __init__(self, message: str, status_code: int = 502):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class ExtractedTestSchema(BaseModel):
    name: Optional[str] = None
    value: Optional[str] = None
    unit: Optional[str] = None
    reference_range: Optional[str] = None
    review_required: bool = False


class ExtractionResponseSchema(BaseModel):
    tests: List[ExtractedTestSchema]


def validate_file_signature(file_bytes: bytes, filename: str, content_type: str) -> Optional[str]:
    """Perform preliminary file signature validation for PDF, PNG, and JPEG.

    Note: File signature checks are preliminary validation, not proof that a file is safe.
    Returns the canonical MIME type if valid, or None if unsupported.
    """
    if not file_bytes or len(file_bytes) < 8:
        return None

    ext = Path(filename or "").suffix.lower()
    ct = (content_type or "").lower()

    if file_bytes.startswith(b"%PDF-"):
        if ext in ("", ".pdf") or "pdf" in ct:
            return "application/pdf"
    elif file_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        if ext in ("", ".png") or "png" in ct:
            return "image/png"
    elif file_bytes.startswith(b"\xff\xd8\xff"):
        if ext in ("", ".jpg", ".jpeg") or "jpeg" in ct or "jpg" in ct:
            return "image/jpeg"

    return None


def _get_client_and_model(timeout_ms: int = GEMINI_EXTRACT_TIMEOUT_MS):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise AIServiceError(
            "Gemini API key is not configured on the server. Please use manual entry or a sample report.",
            status_code=503,
        )
    model_name = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
    client = genai.Client(api_key=api_key, http_options=types.HttpOptions(timeout=timeout_ms))
    return client, model_name


@lru_cache(maxsize=8)
def _load_prompt(filename: str) -> str:
    return (PROMPTS_DIR / filename).read_text(encoding="utf-8")


def _needs_server_review(name: Optional[str], value: Optional[str], unit: Optional[str], ref_range: Optional[str]) -> bool:
    """Independently flag rows with missing, unreadable, or unparseable fields."""
    if not name or not str(name).strip():
        return True
    if not value or not str(value).strip():
        return True
    num, _ = parse_number(str(value).strip().split()[0]) if str(value).strip() else (None, None)
    if num is None:
        return True
    if not unit or not str(unit).strip():
        return True
    if not ref_range or not str(ref_range).strip() or parse_reference_range(str(ref_range)) is None:
        return True
    return False


def validate_extraction_payload(raw_data: object) -> List[Dict]:
    """Validate and normalize extracted JSON structure server-side."""
    if not isinstance(raw_data, dict):
        raise AIServiceError("AI returned an unexpected format. Please try manual entry.", status_code=502)

    tests_raw = raw_data.get("tests")
    if not isinstance(tests_raw, list):
        raise AIServiceError("AI response did not contain a valid test list. Please try manual entry.", status_code=502)

    cleaned: List[Dict] = []
    for item in tests_raw[:100]:
        if not isinstance(item, dict):
            continue
        name = str(item["name"]).strip() if item.get("name") is not None else None
        value = str(item["value"]).strip() if item.get("value") is not None else None
        unit = str(item["unit"]).strip() if item.get("unit") is not None else None
        ref_range = str(item["reference_range"]).strip() if item.get("reference_range") is not None else None

        ai_flag = bool(item.get("review_required", False))
        server_flag = _needs_server_review(name, value, unit, ref_range)

        cleaned.append(
            {
                "name": name,
                "value": value,
                "unit": unit,
                "reference_range": ref_range,
                "review_required": ai_flag or server_flag,
            }
        )

    return cleaned


def extract_report_from_bytes(file_bytes: bytes, mime_type: str) -> List[Dict]:
    """Send PDF or image bytes to Gemini and return validated extracted test rows."""
    client, model_name = _get_client_and_model(timeout_ms=GEMINI_EXTRACT_TIMEOUT_MS)
    system_prompt = _load_prompt("extraction.txt")
    deadline = time.monotonic() + GEMINI_EXTRACT_DEADLINE_SECONDS

    response = None
    for attempt in range(2):
        if time.monotonic() >= deadline:
            raise AIServiceError(
                "Document extraction timed out before completion. Please try again or use manual entry.",
                status_code=504,
            )
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=[
                    types.Part.from_bytes(data=file_bytes, mime_type=mime_type),
                    "Extract the laboratory test rows from this document into the requested JSON schema.",
                ],
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    response_mime_type="application/json",
                    response_schema=ExtractionResponseSchema,
                    temperature=0.0,
                ),
            )
            break
        except Exception as exc:
            msg = str(exc).lower()
            is_unavailable = "503" in msg or "unavailable" in msg
            if is_unavailable and attempt == 0 and (time.monotonic() + 24.0) < deadline:
                time.sleep(1.0)
                continue
            if "timeout" in msg or "timed out" in msg or "deadline" in msg:
                raise AIServiceError(
                    "Gemini API timed out while reading the document. Please try again or use manual entry.",
                    status_code=504,
                ) from exc
            if "429" in msg or "quota" in msg or "rate" in msg:
                raise AIServiceError(
                    "Gemini API rate limit reached. Please wait a moment or use manual entry.",
                    status_code=429,
                ) from exc
            if is_unavailable:
                raise AIServiceError(
                    "Gemini API is temporarily unavailable. Please try again or use manual entry.",
                    status_code=503,
                ) from exc
            raise AIServiceError(
                "Could not extract data from this document right now. You can enter values manually.",
                status_code=502,
            ) from exc

    raw_text = getattr(response, "text", None)
    if not raw_text or not str(raw_text).strip():
        raise AIServiceError(
            "The AI returned an empty response. Please try manual entry.",
            status_code=502,
        )

    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise AIServiceError(
            "The AI returned malformed JSON. Please try manual entry.",
            status_code=502,
        ) from exc

    return validate_extraction_payload(parsed)


def get_unknown_test_definition(test_name: str) -> Optional[str]:
    """Optional educational fallback definition for an unknown test name.

    Validates the test name strictly and never sends patient values or identifiers.
    Returns a validated short string or None if unavailable/unsafe.
    """
    if not test_name or not isinstance(test_name, str):
        return None
    cleaned_name = " ".join(test_name.strip().split())
    if not _TEST_NAME_ALLOWLIST_RE.match(cleaned_name):
        return None
    if _SUSPICIOUS_INPUT_RE.search(cleaned_name):
        return None

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    try:
        client, model_name = _get_client_and_model(timeout_ms=GEMINI_DEF_TIMEOUT_MS)
        system_prompt = _load_prompt("definition.txt")
        response = client.models.generate_content(
            model=model_name,
            contents=f"Laboratory test name: {cleaned_name}",
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.1,
            ),
        )
        text = (getattr(response, "text", None) or "").strip()
    except Exception:
        return None

    if not text or text.upper() == "UNAVAILABLE":
        return None
    if len(text) < 10 or len(text) > 350:
        return None
    if _UNSAFE_OUTPUT_RE.search(text):
        return None
    # Limit to max 3 sentences
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    if len(sentences) > 3:
        return None

    return text


def fetch_unknown_definitions_bounded(
    test_names: List[str],
    max_lookups: int = MAX_UNKNOWN_DEF_LOOKUPS,
    budget_seconds: float = UNKNOWN_DEF_BUDGET_SECONDS,
) -> Dict[str, Optional[str]]:
    """Deduplicate unknown test names, cap lookups, and enforce a strict time budget.

    Uses non-blocking executor shutdown so timed-out API calls never hang the request.
    """
    results: Dict[str, Optional[str]] = {}
    if not os.environ.get("GEMINI_API_KEY", "").strip():
        return results

    unique_pairs: List[tuple[str, str]] = []
    seen: set[str] = set()
    for raw in test_names:
        norm = " ".join((raw or "").strip().lower().split())
        if not norm or norm in seen:
            continue
        seen.add(norm)
        unique_pairs.append((norm, raw.strip()))
        if len(unique_pairs) >= max_lookups:
            break

    if not unique_pairs:
        return results

    deadline = time.monotonic() + budget_seconds
    executor = ThreadPoolExecutor(max_workers=min(3, len(unique_pairs)))
    try:
        future_map = {
            executor.submit(get_unknown_test_definition, display_name): norm
            for norm, display_name in unique_pairs
        }
        for future, norm in future_map.items():
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                results[norm] = None
                continue
            try:
                results[norm] = future.result(timeout=remaining)
            except (FuturesTimeoutError, Exception):
                results[norm] = None
    finally:
        executor.shutdown(wait=False, cancel_futures=True)

    return results
