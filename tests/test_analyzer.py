"""Unit tests for deterministic range analyzer and medical knowledge lookup."""

import pytest

from analyzer import (
    STATUS_ABOVE,
    STATUS_BELOW,
    STATUS_UNKNOWN,
    STATUS_WITHIN,
    build_factual_summary,
    compare_result,
)
from knowledge import TESTS_KNOWLEDGE, find_test_relationships, lookup_test


@pytest.mark.parametrize(
    "value,unit,ref_range,expected",
    [
        ("85", "", "70-100", STATUS_WITHIN),
        ("60", "", "70 - 100", STATUS_BELOW),
        ("110", "", "70 to 100", STATUS_ABOVE),
        ("70", "", "70-100", STATUS_WITHIN),
        ("200", "", "<200", STATUS_ABOVE),
        ("40", "", ">40", STATUS_BELOW),
        ("5.0", "", "Up to 5.0", STATUS_WITHIN),
        ("7,500", "", "4,000-11,000", STATUS_WITHIN),
        ("2,50,000", "", "1,50,000-4,50,000", STATUS_WITHIN),
        ("4,8", "", "3,5-5,0", STATUS_WITHIN),
        ("85 mg/dL", "", "70-100 mg/dL", STATUS_WITHIN),
        ("85 mmol/L", "", "70-100 mg/dL", STATUS_UNKNOWN),
        ("2.5 lakhs/cumm", "", "1.5-4.5 lakhs/cumm", STATUS_WITHIN),
        ("250000 /cumm", "", "150-450 10^3/µL", STATUS_UNKNOWN),
        ("7500 /cumm", "", "4000-11000 /µL", STATUS_WITHIN),
        ("Positive", "", "Negative", STATUS_UNKNOWN),
        ("12.5", "", "M:13-17, F:12-15", STATUS_UNKNOWN),
        ("10.5", "", None, STATUS_UNKNOWN),
        # Additional edge cases
        ("10.5", "", "", STATUS_UNKNOWN),
        ("85", "mg/dL", "70\u2013100 mg/dL", STATUS_WITHIN),  # en-dash
        ("200", "", "<=200", STATUS_WITHIN),
        ("40", "", ">=40", STATUS_WITHIN),
        ("85", "", "100-70", STATUS_UNKNOWN),  # inverted invalid range
        ("4,8", "", "1,000-5,000", STATUS_UNKNOWN),  # conflicting comma styles
        # Fix 1: sex-specific / multi-interval ranges
        ("13.5", "", "13-17 (M) 12-15 (F)", STATUS_UNKNOWN),
        ("13.5", "g/dL", "13\u201317 (M) 12\u201315 (F)", STATUS_UNKNOWN),
        ("85", "", "70-100, 100-125", STATUS_UNKNOWN),
        # Fix 4: standard SI unit aliases & scale preservation
        ("7.5", "10^9/L", "4.0-11.0 10^3/\u00b5L", STATUS_WITHIN),
        ("250", "x10^9/L", "150-450 10^3/uL", STATUS_WITHIN),
        ("4.8", "10^12/L", "4.0-5.5 10^6/\u00b5L", STATUS_WITHIN),
        ("135", "g/L", "12.0-15.5 g/dL", STATUS_UNKNOWN),
        ("7.5", "10^9/L", "4000-11000 /mm3", STATUS_UNKNOWN),
        # Issue 3: conflicting Vitamin D units, pregnancy/age categories, dimensionless Mentzer Index
        ("28", "ng/dL", "30-100 ng/mL", STATUS_UNKNOWN),
        ("11.5", "g/dL", "Pregnant: 11.0-14.0", STATUS_UNKNOWN),
        ("14.2", "", "13.0-18.0", STATUS_WITHIN),
    ],
)
def test_compare_result(value, unit, ref_range, expected):
    result = compare_result(value, unit, ref_range)
    assert result["status"] == expected
    assert isinstance(result["reason"], str) and len(result["reason"]) > 0


def test_invalid_hemoglobin_unit_rejected():
    hb = lookup_test("Hemoglobin")
    res = compare_result("10.5", "g/bl", "12.0-15.5", expected_units=hb["expected_units"])
    assert res["status"] == STATUS_UNKNOWN
    assert "g/bl" in res["reason"]

    res_valid = compare_result("10.5", "g/dL", "12.0-15.5", expected_units=hb["expected_units"])
    assert res_valid["status"] == STATUS_BELOW


def test_knowledge_aliases():
    assert lookup_test("Hb")["canonical_name"] == "Hemoglobin"
    assert lookup_test("HGB")["canonical_name"] == "Hemoglobin"
    assert lookup_test("Haemoglobin")["canonical_name"] == "Hemoglobin"
    assert lookup_test("TLC")["canonical_name"] == "WBC"
    assert lookup_test("Total Leucocyte Count")["canonical_name"] == "WBC"
    assert lookup_test("PLT")["canonical_name"] == "Platelets"
    assert lookup_test("PCV")["canonical_name"] == "Hematocrit"
    assert lookup_test("Unknown XYZ Test") is None


def test_build_factual_summary():
    counts = {
        STATUS_WITHIN: 3,
        STATUS_BELOW: 1,
        STATUS_ABOVE: 1,
        STATUS_UNKNOWN: 1,
    }
    summary = build_factual_summary(counts)
    assert "6 tests" in summary
    assert "3 within" in summary
    assert "1 below" in summary
    assert "1 above" in summary
    assert "1 could not be compared" in summary


def test_range_visual_eligibility_and_boundaries():
    # Eligible two-sided interval
    r_in = compare_result("85", "mg/dL", "70-100 mg/dL")
    assert r_in["range_visual"]["eligible"] is True
    assert r_in["range_visual"]["marker_pct"] == 50.0

    # Equal boundaries handled without division by zero
    r_eq = compare_result("5.0", "", "5.0-5.0")
    assert r_eq["range_visual"]["eligible"] is True
    assert r_eq["range_visual"]["marker_pct"] == 50.0

    # One-sided / missing / incompatible -> not eligible
    assert compare_result("150", "", "<200")["range_visual"]["eligible"] is False
    assert compare_result("55", "", ">40")["range_visual"]["eligible"] is False
    assert compare_result("10.5", "", None)["range_visual"]["eligible"] is False
    assert compare_result("85 mmol/L", "", "70-100 mg/dL")["range_visual"]["eligible"] is False


def test_find_test_relationships():
    rels = find_test_relationships(["Hemoglobin", "RBC", "MCV", "Glucose", "HbA1c"])
    ids = {r["id"] for r in rels}
    assert "rbc_group" in ids
    assert "glucose_hba1c" in ids
    assert "lipid_group" not in ids

    assert find_test_relationships(["Hemoglobin"]) == []


@pytest.mark.parametrize(
    "raw_name,expected_canonical",
    [
        ("Haemoglobin", "Hemoglobin"),
        ("Total W.B.C. Count", "WBC"),
        ("RBC Count", "RBC"),
        ("P.C.V. (HCT)", "Hematocrit"),
        ("M.C.V.", "MCV"),
        ("M.C.H.", "MCH"),
        ("M.C.H.C.", "MCHC"),
        ("R.D.W.-CV", "RDW-CV"),
        ("Platelet Count", "Platelets"),
        ("Mentzer index", "Mentzer Index"),
        ("Serum Calcium (Total)", "Total Calcium"),
        ("TSH (Ultrasensitive)", "TSH"),
        ("Vitamin B12 Level", "Vitamin B12"),
        ("Vit D (25-OH)", "Vitamin D"),
    ],
)
def test_14_reported_aliases_and_distinct_tests(raw_name, expected_canonical):
    entry = lookup_test(raw_name)
    assert entry is not None
    assert entry["canonical_name"] == expected_canonical
    assert entry["explanation"]
    assert entry["explanation_hi"]


def test_clinically_distinct_tests_not_merged():
    assert lookup_test("RDW-CV")["canonical_name"] == "RDW-CV"
    assert lookup_test("RDW-SD")["canonical_name"] == "RDW-SD"
    assert lookup_test("Total Calcium")["canonical_name"] == "Total Calcium"
    assert lookup_test("Ionized Calcium")["canonical_name"] == "Ionized Calcium"
    assert lookup_test("Free T4")["canonical_name"] == "Free T4"
    assert lookup_test("Total T4")["canonical_name"] == "Total T4"


def test_all_knowledge_entries_complete():
    assert len(TESTS_KNOWLEDGE) >= 35
    for entry in TESTS_KNOWLEDGE:
        assert entry["canonical_name"]
        assert entry["explanation"]
        assert entry["explanation_hi"]
        assert entry["source_url"].startswith("https://medlineplus.gov/")
