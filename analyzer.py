"""Deterministic numerical range analyzer for ReportSaathi AI.

Compares verified laboratory measurements strictly against the printed reference
range on the report. Never substitutes generic reference ranges and never
generates clinical diagnoses or verdicts.
"""

import re
from typing import Dict, Optional, Tuple

STATUS_WITHIN = "Within range"
STATUS_BELOW = "Below range"
STATUS_ABOVE = "Above range"
STATUS_UNKNOWN = "Couldn't compare"

# Unicode dashes normalized to ASCII hyphen-minus
_DASH_RE = re.compile(r"[\u2012\u2013\u2014\u2015\u2212]")

# Number format patterns
_STANDARD_NUM_RE = re.compile(r"^[+-]?\d+(?:\.\d+)?$")
_WESTERN_GROUP_RE = re.compile(r"^[+-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?$")
_INDIAN_GROUP_RE = re.compile(r"^[+-]?\d{1,2}(?:,\d{2})*,\d{3}(?:\.\d+)?$")
_DECIMAL_COMMA_RE = re.compile(r"^[+-]?\d+,\d{1,2}$")

# Extract leading number + optional trailing unit from a value string
_VALUE_SPLIT_RE = re.compile(
    r"^\s*([+-]?\d[\d.,]*)\s*(.*?)\s*$"
)

# Unit alias map -> canonical scale identifier
# Equivalent count units map to "per_ul"; distinct scales remain separate!
_UNIT_ALIASES: Dict[str, str] = {
    "/cumm": "per_ul",
    "/cmm": "per_ul",
    "/ul": "per_ul",
    "cells/ul": "per_ul",
    "cells/cumm": "per_ul",
    "cumm": "per_ul",
    "/mm3": "per_ul",
    "/mm^3": "per_ul",
    "10^3/ul": "10e3_per_ul",
    "10^3/cumm": "10e3_per_ul",
    "10*3/ul": "10e3_per_ul",
    "x10^3/ul": "10e3_per_ul",
    "k/ul": "10e3_per_ul",
    "thousands/ul": "10e3_per_ul",
    "10^9/l": "10e3_per_ul",
    "x10^9/l": "10e3_per_ul",
    "10*9/l": "10e3_per_ul",
    "10e9/l": "10e3_per_ul",
    "10^6/ul": "10e6_per_ul",
    "10^6/cumm": "10e6_per_ul",
    "m/ul": "10e6_per_ul",
    "mill/cumm": "10e6_per_ul",
    "millions/ul": "10e6_per_ul",
    "10^12/l": "10e6_per_ul",
    "x10^12/l": "10e6_per_ul",
    "10*12/l": "10e6_per_ul",
    "10e12/l": "10e6_per_ul",
    "lakhs/cumm": "lakhs_per_ul",
    "lakh/cumm": "lakhs_per_ul",
    "lakhs/ul": "lakhs_per_ul",
    "lakh/ul": "lakhs_per_ul",
    "g/dl": "g/dl",
    "gm/dl": "g/dl",
    "g%": "g/dl",
    "gm%": "g/dl",
    "mg/dl": "mg/dl",
    "ng/dl": "ng/dl",
    "ng/ml": "ng/ml",
    "pg/ml": "pg/ml",
    "miu/l": "miu/l",
    "uiu/ml": "miu/l",
    "mu/l": "miu/l",
    "mmol/l": "mmol/l",
    "umol/l": "umol/l",
    "meq/l": "meq/l",
    "mg/l": "mg/l",
    "mm/hr": "mm/hr",
    "mm/1sthr": "mm/hr",
    "g/l": "g/l",
    "%": "percent",
    "fl": "fl",
    "pg": "pg",
    "u/l": "u/l",
    "iu/l": "u/l",
    "ratio": "dimensionless",
    "index": "dimensionless",
}


def normalize_unit(unit_str: Optional[str]) -> str:
    """Normalize a unit string conservatively without cross-scale conversion."""
    if not unit_str or not isinstance(unit_str, str):
        return ""
    cleaned = unit_str.strip().lower()
    cleaned = cleaned.replace("\u00b5", "u").replace("\u03bc", "u")
    cleaned = re.sub(r"\s+", "", cleaned)
    return _UNIT_ALIASES.get(cleaned, cleaned)


def parse_number(num_str: str) -> Tuple[Optional[float], Optional[str]]:
    """Parse a numeric string and return (float_value, notation_style).

    notation_style is one of: 'standard', 'western_group', 'indian_group', 'decimal_comma'.
    Returns (None, None) if ambiguous or non-numeric.
    """
    if not num_str or not isinstance(num_str, str):
        return None, None
    s = num_str.strip()
    if not s:
        return None, None

    if _STANDARD_NUM_RE.match(s):
        return float(s), "standard"

    if _INDIAN_GROUP_RE.match(s) and not _WESTERN_GROUP_RE.match(s):
        return float(s.replace(",", "")), "indian_group"

    if _WESTERN_GROUP_RE.match(s):
        return float(s.replace(",", "")), "western_group"

    if _DECIMAL_COMMA_RE.match(s):
        return float(s.replace(",", ".")), "decimal_comma"

    return None, None


def _notations_compatible(style_a: Optional[str], style_b: Optional[str]) -> bool:
    """Ensure decimal-comma and thousands-grouping notations do not conflict."""
    if not style_a or not style_b:
        return True
    if style_a == "decimal_comma" and style_b in ("western_group", "indian_group"):
        return False
    if style_b == "decimal_comma" and style_a in ("western_group", "indian_group"):
        return False
    return True


def _split_value_and_unit(raw_value: Optional[str], explicit_unit: Optional[str]) -> Tuple[Optional[str], str, bool]:
    """Separate numeric token and embedded unit from raw_value.

    Returns (numeric_str, resolved_unit, has_unit_conflict).
    """
    if raw_value is None:
        return None, (explicit_unit or "").strip(), False
    text = str(raw_value).strip()
    if not text:
        return None, (explicit_unit or "").strip(), False

    m = _VALUE_SPLIT_RE.match(text)
    if not m:
        return None, (explicit_unit or "").strip(), False

    num_part, embedded_unit = m.group(1), m.group(2).strip()
    exp_unit = (explicit_unit or "").strip()

    if embedded_unit and exp_unit:
        if normalize_unit(embedded_unit) != normalize_unit(exp_unit):
            return num_part, exp_unit, True
        return num_part, exp_unit, False

    return num_part, (exp_unit or embedded_unit), False


def _is_valid_trailing_unit(unit_raw: str) -> bool:
    """Validate that trailing text after a reference range is a unit, not extra ranges/categories."""
    if not unit_raw:
        return True
    if re.search(r"[,;:()<>≤≥=]", unit_raw):
        return False
    if re.search(r"\d\s*(?:-|to)\s*\d", unit_raw, re.IGNORECASE):
        return False
    if re.search(r"\b(?:m|f|male|female|adult|child|children|men|women)\b", unit_raw, re.IGNORECASE):
        return False
    # Allow digits only inside scientific-notation powers or /mm3
    stripped = re.sub(r"(?:x?\s*10[\^*e]\d+|mm\^?3)", "", unit_raw, flags=re.IGNORECASE)
    if re.search(r"\d", stripped):
        return False
    return True


def parse_reference_range(range_str: Optional[str]) -> Optional[Dict]:
    """Parse a printed reference range string into a structured comparison spec.

    Returns a dict with keys:
      - kind: 'interval' | 'lt' | 'lte' | 'gt' | 'gte'
      - low / high / bound: float
      - styles: set of notation styles used
      - unit: embedded unit string (may be empty)
    Returns None if missing, invalid, sex-specific, tiered, or unparseable.
    """
    if not range_str or not isinstance(range_str, str):
        return None

    text = _DASH_RE.sub("-", range_str.strip())
    if not text:
        return None

    # Reject sex-specific, pregnancy/age-specific, parenthetical, multi-clause, or tiered categories
    lower_text = text.lower()
    if any(ch in text for ch in (":", ";", "(", ")")) or any(
        kw in lower_text
        for kw in (
            "male",
            "female",
            "pregnant",
            "pregnancy",
            "trimester",
            "pediatric",
            "paediatric",
            "neonate",
            "newborn",
            "child",
            "adult",
            "age",
            "years",
            "yrs",
            "borderline",
            "desirable",
            "optimal",
            "high risk",
            "low risk",
            "postmenopausal",
        )
    ):
        return None
    if re.search(r"\b(?:m|f)\b", lower_text):
        return None

    # Pattern 1: "Up to X [unit]" (inclusive upper bound)
    m_upto = re.match(r"^\s*up\s*to\s+([+-]?\d[\d.,]*)\s*(.*?)\s*$", text, re.IGNORECASE)
    if m_upto:
        unit_raw = m_upto.group(2).strip()
        if not _is_valid_trailing_unit(unit_raw):
            return None
        bound, style = parse_number(m_upto.group(1))
        if bound is None:
            return None
        return {"kind": "lte", "bound": bound, "styles": {style}, "unit": unit_raw}

    # Pattern 2: Inequality "<200", "<=200", ">40", ">=40" (with optional unicode <= / >=)
    m_ineq = re.match(r"^\s*(<=|>=|<|>|≤|≥)\s*([+-]?\d[\d.,]*)\s*(.*?)\s*$", text)
    if m_ineq:
        op_raw, num_raw, unit_raw = m_ineq.group(1), m_ineq.group(2), m_ineq.group(3).strip()
        if not _is_valid_trailing_unit(unit_raw):
            return None
        bound, style = parse_number(num_raw)
        if bound is None:
            return None
        op_map = {"<": "lt", "<=": "lte", "≤": "lte", ">": "gt", ">=": "gte", "≥": "gte"}
        return {"kind": op_map[op_raw], "bound": bound, "styles": {style}, "unit": unit_raw}

    # Pattern 3: Interval "70-100", "70 - 100", "70 to 100 [unit]"
    m_interval = re.match(
        r"^\s*([+-]?\d[\d.,]*)\s*(?:-|to)\s*([+-]?\d[\d.,]*)\s*(.*?)\s*$",
        text,
        re.IGNORECASE,
    )
    if m_interval:
        low_raw, high_raw, unit_raw = m_interval.group(1), m_interval.group(2), m_interval.group(3).strip()
        if not _is_valid_trailing_unit(unit_raw):
            return None
        low, style_low = parse_number(low_raw)
        high, style_high = parse_number(high_raw)
        if low is None or high is None:
            return None
        if not _notations_compatible(style_low, style_high):
            return None
        if low > high:
            return None
        return {
            "kind": "interval",
            "low": low,
            "high": high,
            "styles": {style_low, style_high},
            "unit": unit_raw,
        }

    return None


_NO_VISUAL = {"eligible": False}


def _unknown_result(reason: str, meaning: str, reason_hi: str = "") -> Dict:
    return {
        "status": STATUS_UNKNOWN,
        "reason": reason,
        "reason_hi": reason_hi or reason,
        "status_meaning": meaning,
        "range_visual": dict(_NO_VISUAL),
    }


def _build_range_visual(val_num: float, range_spec: Dict) -> Dict:
    """Compute marker and interval coordinates for two-sided numeric ranges."""
    if range_spec.get("kind") != "interval":
        return dict(_NO_VISUAL)
    low = float(range_spec["low"])
    high = float(range_spec["high"])
    span = high - low

    if span <= 0:
        if val_num < low:
            marker_pct = 12.0
        elif val_num > high:
            marker_pct = 88.0
        else:
            marker_pct = 50.0
    elif val_num < low:
        ratio = min(1.0, (low - val_num) / span)
        marker_pct = max(4.0, 23.0 - ratio * 19.0)
    elif val_num > high:
        ratio = min(1.0, (val_num - high) / span)
        marker_pct = min(96.0, 77.0 + ratio * 19.0)
    else:
        marker_pct = 25.0 + ((val_num - low) / span) * 50.0

    return {
        "eligible": True,
        "low": low,
        "high": high,
        "value": val_num,
        "range_start_pct": 25.0,
        "range_end_pct": 75.0,
        "marker_pct": round(marker_pct, 1),
    }


def compare_result(
    value: Optional[str],
    unit: Optional[str],
    reference_range: Optional[str],
    expected_units: Optional[list] = None,
) -> Dict[str, str]:
    """Deterministically compare a measurement against its printed reference range.

    Returns a dict with:
      - status: one of 'Within range', 'Below range', 'Above range', "Couldn't compare"
      - reason: short explanation of the comparison or why it was unavailable
      - status_meaning: neutral, patient-friendly explanation of the status
    """
    if reference_range is None or not str(reference_range).strip():
        return _unknown_result(
            "Missing printed reference range.",
            "A comparison could not be made because no reference range was provided.",
            "मुद्रित संदर्भ सीमा उपलब्ध नहीं है।",
        )

    num_str, val_unit, unit_conflict = _split_value_and_unit(value, unit)
    if unit_conflict:
        return _unknown_result(
            "Conflicting measurement units.",
            "A comparison could not be made because the measurement units conflict.",
            "माप की इकाइयाँ परस्पर मेल नहीं खातीं।",
        )

    val_num, val_style = parse_number(num_str) if num_str is not None else (None, None)
    if val_num is None:
        return _unknown_result(
            "Non-numeric or unreadable measurement value.",
            "A numerical comparison is not available for non-numeric or incomplete values.",
            "गैर-संख्यात्मक या अपठनीय मान।",
        )

    range_spec = parse_reference_range(reference_range)
    if range_spec is None:
        return _unknown_result(
            "Unsupported, invalid, or unresolved reference range format.",
            "A comparison could not be made automatically because the reference range is "
            "tiered, sex-specific, or in an unsupported format.",
            "असमर्थित, बहु-श्रेणी, लिंग/आयु-विशिष्ट या अमान्य संदर्भ सीमा प्रारूप।",
        )

    # Check number notation consistency between value and range
    for r_style in range_spec["styles"]:
        if not _notations_compatible(val_style, r_style):
            return _unknown_result(
                "Ambiguous or conflicting decimal/thousands comma notation.",
                "A comparison could not be made because the number formatting is ambiguous.",
                "दशमलव या हज़ार-विभाजक प्रारूप अस्पष्ट है।",
            )

    # Check unit compatibility
    norm_val_unit = normalize_unit(val_unit)
    norm_range_unit = normalize_unit(range_spec["unit"])
    if norm_val_unit and norm_range_unit and norm_val_unit != norm_range_unit:
        return _unknown_result(
            f"Incompatible units ({val_unit} vs {range_spec['unit']}).",
            "A comparison could not be made because the measurement and reference range use different units.",
            f"इकाइयाँ मेल नहीं खातीं ({val_unit} बनाम {range_spec['unit']})।",
        )

    # Validate supplied unit against known test's expected units when available
    if expected_units and norm_val_unit:
        allowed_norm = {normalize_unit(u) for u in expected_units}
        if norm_val_unit not in allowed_norm:
            return _unknown_result(
                f"Unsupported or invalid unit '{val_unit}' for this test.",
                f"A comparison could not be made because '{val_unit}' is not a recognized "
                "measurement unit for this test.",
                f"इस जांच के लिए '{val_unit}' एक मान्य इकाई नहीं है।",
            )

    # Perform deterministic comparison
    kind = range_spec["kind"]
    if kind == "interval":
        if val_num < range_spec["low"]:
            status = STATUS_BELOW
        elif val_num > range_spec["high"]:
            status = STATUS_ABOVE
        else:
            status = STATUS_WITHIN
    elif kind == "lt":
        status = STATUS_WITHIN if val_num < range_spec["bound"] else STATUS_ABOVE
    elif kind == "lte":
        status = STATUS_WITHIN if val_num <= range_spec["bound"] else STATUS_ABOVE
    elif kind == "gt":
        status = STATUS_WITHIN if val_num > range_spec["bound"] else STATUS_BELOW
    elif kind == "gte":
        status = STATUS_WITHIN if val_num >= range_spec["bound"] else STATUS_BELOW
    else:
        status = STATUS_UNKNOWN

    meanings = {
        STATUS_WITHIN: "This value falls inside the reference range printed on the report.",
        STATUS_BELOW: "This value is lower than the reference range printed on the report. A doctor can explain what this means for you.",
        STATUS_ABOVE: "This value is higher than the reference range printed on the report. A doctor can explain what this means for you.",
        STATUS_UNKNOWN: "A comparison could not be made with the provided information.",
    }

    return {
        "status": status,
        "reason": "Compared against verified printed reference range.",
        "reason_hi": "सत्यापित मुद्रित संदर्भ सीमा के आधार पर तुलना की गई।",
        "status_meaning": meanings[status],
        "range_visual": _build_range_visual(val_num, range_spec),
    }


def build_factual_summary(counts: Dict[str, int]) -> str:
    """Generate a concise, neutral summary sentence from Python-calculated counts."""
    total = sum(counts.values())
    if total == 0:
        return "No laboratory tests were analyzed."

    within = counts.get(STATUS_WITHIN, 0)
    below = counts.get(STATUS_BELOW, 0)
    above = counts.get(STATUS_ABOVE, 0)
    unknown = counts.get(STATUS_UNKNOWN, 0)

    noun = "test" if total == 1 else "tests"
    return (
        f"This report contains {total} {noun}. "
        f"{within} within the supplied reference ranges, "
        f"{below} below, {above} above, and {unknown} could not be compared."
    )
