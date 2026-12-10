"""Medical knowledge dictionary for ReportSaathi AI.

Provides plain-English educational explanations, unit aliases, and authoritative
MedlinePlus links for 15 common laboratory tests. This module is strictly
educational and never provides diagnoses or treatment recommendations.
"""

from typing import Dict, List, Optional


TESTS_KNOWLEDGE: List[Dict] = [
    {
        "canonical_name": "Hemoglobin",
        "aliases": ["hemoglobin", "haemoglobin", "hb", "hgb"],
        "expected_units": ["g/dl", "gm/dl", "g%", "gm%"],
        "explanation": (
            "Hemoglobin is a protein in red blood cells that carries oxygen from your "
            "lungs to tissues throughout your body."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/hemoglobin-test/",
    },
    {
        "canonical_name": "RBC",
        "aliases": ["rbc", "rbc count", "red blood cell", "red blood cells", "red blood cell count", "erythrocyte count"],
        "expected_units": ["10^6/ul", "10^12/l", "x10^12/l", "mill/cumm", "millions/ul", "m/ul"],
        "explanation": (
            "Red blood cell (RBC) count measures the number of red blood cells in a "
            "sample of blood, which transport oxygen around the body."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/red-blood-cell-rbc-count/",
    },
    {
        "canonical_name": "WBC",
        "aliases": [
            "wbc",
            "wbc count",
            "white blood cell",
            "white blood cells",
            "white blood cell count",
            "tlc",
            "total leucocyte count",
            "total leukocyte count",
            "leukocyte count",
            "leucocyte count",
        ],
        "expected_units": ["/cumm", "/ul", "cells/ul", "10^3/ul", "10^9/l", "x10^9/l"],
        "explanation": (
            "White blood cell (WBC) count measures the number of white blood cells, "
            "which are part of the immune system that helps defend against infection."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/white-blood-count-wbc/",
    },
    {
        "canonical_name": "Platelets",
        "aliases": ["platelets", "platelet count", "plt", "thrombocyte count"],
        "expected_units": ["/cumm", "/ul", "10^3/ul", "10^9/l", "x10^9/l", "lakhs/cumm"],
        "explanation": (
            "Platelets are tiny blood cell fragments that help blood clot to slow or "
            "stop bleeding when a blood vessel is injured."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/platelet-tests/",
    },
    {
        "canonical_name": "Hematocrit",
        "aliases": ["hematocrit", "haematocrit", "hct", "pcv", "packed cell volume"],
        "expected_units": ["%"],
        "explanation": (
            "Hematocrit (also called PCV) measures the percentage of your total blood "
            "volume that is made up of red blood cells."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/hematocrit-test/",
    },
    {
        "canonical_name": "MCV",
        "aliases": ["mcv", "mean corpuscular volume"],
        "expected_units": ["fl"],
        "explanation": (
            "Mean corpuscular volume (MCV) measures the average size of your red blood cells."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    {
        "canonical_name": "MCH",
        "aliases": ["mch", "mean corpuscular hemoglobin", "mean corpuscular haemoglobin"],
        "expected_units": ["pg"],
        "explanation": (
            "Mean corpuscular hemoglobin (MCH) measures the average amount of "
            "hemoglobin contained in a single red blood cell."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    {
        "canonical_name": "MCHC",
        "aliases": [
            "mchc",
            "mean corpuscular hemoglobin concentration",
            "mean corpuscular haemoglobin concentration",
        ],
        "expected_units": ["g/dl", "%"],
        "explanation": (
            "Mean corpuscular hemoglobin concentration (MCHC) measures the average "
            "concentration of hemoglobin inside your red blood cells."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    {
        "canonical_name": "RDW",
        "aliases": ["rdw", "rdw-cv", "rdw-sd", "red cell distribution width"],
        "expected_units": ["%", "fl"],
        "explanation": (
            "Red cell distribution width (RDW) measures how much your red blood cells "
            "vary in size and volume."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/rdw-red-cell-distribution-width/",
    },
    {
        "canonical_name": "Total cholesterol",
        "aliases": ["total cholesterol", "cholesterol total", "cholesterol", "serum cholesterol"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": (
            "Total cholesterol measures the overall amount of cholesterol - a waxy, "
            "fat-like substance - circulating in your blood."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/cholesterol-levels/",
    },
    {
        "canonical_name": "LDL",
        "aliases": ["ldl", "ldl cholesterol", "ldl-c", "low-density lipoprotein"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": (
            "Low-density lipoprotein (LDL) cholesterol is a type of blood fat particle "
            "that carries cholesterol to tissues and can build up in blood vessel walls."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/cholesterol-levels/",
    },
    {
        "canonical_name": "HDL",
        "aliases": ["hdl", "hdl cholesterol", "hdl-c", "high-density lipoprotein"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": (
            "High-density lipoprotein (HDL) cholesterol is a type of blood fat particle "
            "that helps carry excess cholesterol away from tissues back to the liver."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/cholesterol-levels/",
    },
    {
        "canonical_name": "Triglycerides",
        "aliases": ["triglycerides", "triglyceride", "tg", "trigs"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": (
            "Triglycerides are a type of fat found in the blood that the body uses "
            "to store and transport energy from food."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/triglycerides-test/",
    },
    {
        "canonical_name": "Glucose",
        "aliases": [
            "glucose",
            "blood glucose",
            "fasting glucose",
            "fasting blood sugar",
            "fbs",
            "random blood sugar",
            "rbs",
            "blood sugar",
            "plasma glucose",
        ],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": (
            "Glucose is the main sugar in your blood and serves as a primary source "
            "of energy for your body's cells."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/blood-glucose-test/",
    },
    {
        "canonical_name": "Creatinine",
        "aliases": ["creatinine", "serum creatinine", "creat", "scr"],
        "expected_units": ["mg/dl", "umol/l"],
        "explanation": (
            "Creatinine is a natural waste product from normal muscle breakdown that "
            "healthy kidneys filter out of the blood."
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/creatinine-test/",
    },
]

# Build fast case-insensitive lookup index
_ALIAS_INDEX: Dict[str, Dict] = {}
for _entry in TESTS_KNOWLEDGE:
    for _alias in _entry["aliases"]:
        _ALIAS_INDEX[_alias.strip().lower()] = _entry


def lookup_test(test_name: Optional[str]) -> Optional[Dict]:
    """Look up a test by exact case-insensitive alias match.

    Returns the knowledge entry dict or None if not found.
    """
    if not test_name or not isinstance(test_name, str):
        return None
    normalized = " ".join(test_name.strip().lower().split())
    return _ALIAS_INDEX.get(normalized)


# Fixed, neutral doctor-question templates (non-diagnostic)
GENERAL_DOCTOR_QUESTIONS: List[str] = [
    "What does this result mean for me in the context of my overall health?",
    "What reference range applies to this test for my age and situation?",
    "How should I understand these measurements alongside my other results?",
    "Which of these results should we discuss first?",
]

STATUS_SPECIFIC_QUESTIONS: Dict[str, List[str]] = {
    "Within range": [
        "What does this result mean for me?",
        "Are there any other factors we should consider alongside this result?",
    ],
    "Below range": [
        "What does this result mean for me?",
        "What reference range applies to this test, and what could cause a lower reading?",
        "Should this test be repeated or checked alongside other results?",
    ],
    "Above range": [
        "What does this result mean for me?",
        "What reference range applies to this test, and what could cause a higher reading?",
        "How should I understand this measurement alongside my other results?",
    ],
    "Couldn't compare": [
        "What reference range applies to this test?",
        "Could you help me interpret this measurement?",
    ],
}


def get_test_questions(status: str) -> List[str]:
    """Return fixed, neutral discussion questions for a given comparison status."""
    return list(STATUS_SPECIFIC_QUESTIONS.get(status, GENERAL_DOCTOR_QUESTIONS[:2]))


def get_report_doctor_questions(counts: Dict[str, int]) -> List[str]:
    """Select neutral, template-based doctor questions tailored to report counts."""
    questions = [
        "What do these results mean for me in the context of my overall health?",
        "Which of these results should we discuss first?",
    ]
    if counts.get("Below range", 0) > 0 or counts.get("Above range", 0) > 0:
        questions.append(
            "What factors could explain values outside the printed reference ranges, and should any be rechecked?"
        )
    if counts.get("Couldn't compare", 0) > 0:
        questions.append(
            "What reference range applies to the measurements that could not be compared automatically?"
        )
    questions.append("How should I understand these measurements alongside my other results?")
    return questions
