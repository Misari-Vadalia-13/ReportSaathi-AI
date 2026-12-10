"""Flask application for ReportSaathi AI."""

import json
import os
import time
from collections import deque
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from ai_service import (
    AIServiceError,
    extract_report_from_bytes,
    fetch_unknown_definitions_bounded,
    validate_file_signature,
)
from analyzer import (
    STATUS_ABOVE,
    STATUS_BELOW,
    STATUS_UNKNOWN,
    STATUS_WITHIN,
    build_factual_summary,
    compare_result,
)
from knowledge import (
    find_test_relationships,
    get_report_doctor_questions,
    get_report_doctor_questions_hi,
    get_test_questions,
    get_test_questions_hi,
    lookup_test,
)

load_dotenv()

MAX_UPLOAD_BYTES = 4 * 1024 * 1024  # 4 MB (stays under Vercel's 4.5 MB payload limit)
SAMPLES_DIR = Path(__file__).resolve().parent / "samples"
SAMPLE_FILES = {
    "cbc": "sample_cbc.json",
    "glucose_lipid": "sample_glucose_lipid.json",
    "thyroid_wellness": "sample_thyroid_wellness.json",
    "clean": "sample_clean.json",
    "blurry": "sample_blurry.json",
    "missing_ranges": "sample_missing_ranges.json",
    "prompt_injection": "sample_prompt_injection.json",
}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_BYTES

# Lightweight per-IP rate limiting (in-memory; resets per serverless instance)
_RATE_WINDOW_SECONDS = 60
_EXTRACT_MAX_REQUESTS = 20
_ANALYZE_MAX_REQUESTS = 60
_extract_request_log: dict[str, deque] = {}
_analyze_request_log: dict[str, deque] = {}


def _check_bucket(
    log_store: dict[str, deque],
    client_ip: str,
    max_requests: int,
    now: float | None = None,
) -> bool:
    """Return True if client_ip has exceeded max_requests within the window."""
    ts = now if now is not None else time.monotonic()
    bucket = log_store.setdefault(client_ip, deque())
    while bucket and ts - bucket[0] > _RATE_WINDOW_SECONDS:
        bucket.popleft()
    if len(bucket) >= max_requests:
        return True
    bucket.append(ts)
    return False


def _is_rate_limited(client_ip: str, now: float | None = None) -> bool:
    """Return True if client_ip has exceeded the extraction rate limit."""
    return _check_bucket(_extract_request_log, client_ip, _EXTRACT_MAX_REQUESTS, now=now)


def _is_analyze_rate_limited(client_ip: str, now: float | None = None) -> bool:
    """Return True if client_ip has exceeded the analysis rate limit."""
    return _check_bucket(_analyze_request_log, client_ip, _ANALYZE_MAX_REQUESTS, now=now)


@app.route("/", methods=["GET"])
def index():
    """Serve the single-page application."""
    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health():
    """Return basic service status without calling Gemini."""
    return jsonify(
        {
            "status": "ok",
            "service": "ReportSaathi AI",
            "gemini_configured": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
        }
    )


@app.route("/api/sample", methods=["GET"])
def get_sample():
    """Return a clearly marked fictional sample report."""
    sample_id = request.args.get("id", "clean").strip().lower()
    filename = SAMPLE_FILES.get(sample_id, SAMPLE_FILES["clean"])
    sample_path = SAMPLES_DIR / filename
    if not sample_path.exists():
        return jsonify({"error": "Sample report not found."}), 404
    data = json.loads(sample_path.read_text(encoding="utf-8"))
    return jsonify(data)


@app.route("/api/extract", methods=["POST"])
def extract_report():
    """Validate uploaded PDF/image and extract structured test rows via Gemini."""
    if not app.config.get("TESTING"):
        client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "unknown").split(",")[0].strip()
        if _is_rate_limited(client_ip):
            return jsonify({"error": "Too many extraction requests. Please wait a minute or use manual entry."}), 429

    consent = request.form.get("consent", "").strip().lower()
    if consent not in ("true", "1", "yes", "on"):
        return jsonify({"error": "Please confirm consent before sending a document to Gemini."}), 400

    uploaded = request.files.get("file")
    if uploaded is None or not uploaded.filename:
        return jsonify({"error": "Please select a PDF, PNG, or JPEG file to upload."}), 400

    file_bytes = uploaded.read()
    if not file_bytes:
        return jsonify({"error": "The uploaded file is empty."}), 400
    if len(file_bytes) > MAX_UPLOAD_BYTES:
        return jsonify({"error": "File is too large. Maximum allowed size is 4 MB."}), 413

    mime_type = validate_file_signature(file_bytes, uploaded.filename, uploaded.content_type or "")
    if mime_type is None:
        return jsonify({"error": "Unsupported or invalid file format. Please upload a valid PDF, PNG, or JPEG."}), 400

    try:
        tests = extract_report_from_bytes(file_bytes, mime_type)
    except AIServiceError as exc:
        return jsonify({"error": exc.message}), exc.status_code

    return jsonify({"tests": tests})


@app.route("/api/analyze", methods=["POST"])
def analyze_report():
    """Deterministically analyze verified test entries and return explanations."""
    if not app.config.get("TESTING"):
        client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "unknown").split(",")[0].strip()
        if _is_analyze_rate_limited(client_ip):
            return jsonify({"error": "Too many analysis requests. Please wait a minute and try again."}), 429

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Invalid JSON request body."}), 400

    if not payload.get("verified"):
        return jsonify({"error": "Please confirm that you have reviewed the test values before analyzing."}), 400

    tests_input = payload.get("tests")
    if not isinstance(tests_input, list) or len(tests_input) == 0:
        return jsonify({"error": "Please provide at least one test entry to analyze."}), 400

    if len(tests_input) > 100:
        return jsonify({"error": "Too many test entries in a single request (maximum 100)."}), 400

    counts = {
        STATUS_WITHIN: 0,
        STATUS_BELOW: 0,
        STATUS_ABOVE: 0,
        STATUS_UNKNOWN: 0,
    }
    analyzed_tests = []
    unknown_names: list[str] = []

    for item in tests_input:
        if not isinstance(item, dict):
            continue
        raw_name = str(item.get("name") or "").strip()[:100]
        raw_value = str(item.get("value") or "").strip()[:50]
        raw_unit = str(item.get("unit") or "").strip()[:40]
        raw_range = str(item.get("reference_range") or "").strip()[:100]

        if not raw_name and not raw_value:
            continue

        kb_entry = lookup_test(raw_name)
        expected_units = kb_entry["expected_units"] if kb_entry else None
        comparison = compare_result(raw_value, raw_unit, raw_range, expected_units=expected_units)
        status = comparison["status"]
        counts[status] = counts.get(status, 0) + 1
        if kb_entry:
            canonical_name = kb_entry["canonical_name"]
            explanation = kb_entry["explanation"]
            explanation_hi = kb_entry.get("explanation_hi")
            source_name = kb_entry["source_name"]
            source_url = kb_entry["source_url"]
        else:
            canonical_name = None
            explanation = None
            explanation_hi = None
            source_name = None
            source_url = None
            if raw_name:
                unknown_names.append(raw_name)

        analyzed_tests.append(
            {
                "original_name": raw_name or "Unnamed test",
                "canonical_name": canonical_name,
                "value": raw_value or "-",
                "unit": raw_unit,
                "reference_range": raw_range or "Not provided",
                "status": status,
                "reason": comparison["reason"],
                "reason_hi": comparison.get("reason_hi", comparison["reason"]),
                "status_meaning": comparison["status_meaning"],
                "range_visual": comparison.get("range_visual", {"eligible": False}),
                "explanation": explanation,
                "explanation_hi": explanation_hi,
                "ai_generated_explanation": False,
                "source_name": source_name,
                "source_url": source_url,
                "questions": get_test_questions(status),
                "questions_hi": get_test_questions_hi(status),
            }
        )

    if not analyzed_tests:
        return jsonify({"error": "No valid test rows were provided."}), 400

    if unknown_names:
        ai_defs = fetch_unknown_definitions_bounded(unknown_names)
        for entry in analyzed_tests:
            if entry["explanation"] is None:
                norm_key = " ".join(entry["original_name"].strip().lower().split())
                ai_def = ai_defs.get(norm_key)
                if ai_def:
                    entry["explanation"] = ai_def
                    entry["ai_generated_explanation"] = True
                else:
                    entry["explanation"] = "Explanation unavailable."
    else:
        for entry in analyzed_tests:
            if entry["explanation"] is None:
                entry["explanation"] = "Explanation unavailable."

    canonical_names = [t["canonical_name"] for t in analyzed_tests if t["canonical_name"]]
    relationships = find_test_relationships(canonical_names)

    within = counts[STATUS_WITHIN]
    below = counts[STATUS_BELOW]
    above = counts[STATUS_ABOVE]
    unknown = counts[STATUS_UNKNOWN]
    total = within + below + above + unknown
    summary_hi = (
        f"इस रिपोर्ट में {total} जांच शामिल हैं: {within} दी गई संदर्भ सीमा के भीतर, "
        f"{below} सीमा से कम, {above} सीमा से अधिक, और {unknown} की तुलना नहीं हो सकी।"
    )

    return jsonify(
        {
            "counts": {
                "within": within,
                "below": below,
                "above": above,
                "unknown": unknown,
            },
            "summary": build_factual_summary(counts),
            "summary_hi": summary_hi,
            "tests": analyzed_tests,
            "relationships": relationships,
            "doctor_questions": get_report_doctor_questions(counts),
            "doctor_questions_hi": get_report_doctor_questions_hi(counts),
            "disclaimer": (
                "ReportSaathi AI is an educational demonstration and does not provide medical "
                "diagnoses, prescriptions, treatment recommendations or clinical decisions. "
                "Please discuss your results with a qualified healthcare professional."
            ),
        }
    )


@app.errorhandler(413)
def request_entity_too_large(_error):
    """Return friendly JSON error when an upload exceeds 4 MB."""
    return jsonify({"error": "File is too large. Maximum allowed size is 4 MB."}), 413


if __name__ == "__main__":
    is_dev = os.environ.get("FLASK_ENV", "production").lower() == "development"
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=is_dev)
