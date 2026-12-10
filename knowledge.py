"""Medical knowledge dictionary for ReportSaathi AI.

Provides plain-English and Hindi educational explanations, unit aliases,
authoritative MedlinePlus links, neutral doctor questions, and deterministic
educational test-group relationships. Never provides diagnoses or treatment advice.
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
        "explanation_hi": (
            "हीमोग्लोबिन लाल रक्त कोशिकाओं में मौजूद एक प्रोटीन है जो फेफड़ों से शरीर के "
            "अन्य हिस्सों तक ऑक्सीजन पहुँचाने में मदद करता है।"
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
        "explanation_hi": (
            "आरबीसी (लाल रक्त कोशिका) काउंट रक्त के नमूने में लाल रक्त कोशिकाओं की संख्या "
            "मापता है, जो शरीर में ऑक्सीजन ले जाती हैं।"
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
        "explanation_hi": (
            "डब्ल्यूबीसी (श्वेत रक्त कोशिका) काउंट रक्त में श्वेत रक्त कोशिकाओं की संख्या "
            "मापता है, जो शरीर की प्रतिरक्षा प्रणाली का हिस्सा हैं।"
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
        "explanation_hi": (
            "प्लेटलेट्स रक्त में छोटे कण होते हैं जो चोट लगने पर रक्त का थक्का जमाकर "
            "रक्तस्राव रोकने में मदद करते हैं।"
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
        "explanation_hi": (
            "हेमटोक्रिट (जिसे PCV भी कहते हैं) यह मापता है कि आपके कुल रक्त आयतन का "
            "कितना प्रतिशत हिस्सा लाल रक्त कोशिकाओं से बना है।"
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
        "explanation_hi": (
            "एमसीवी (MCV) आपकी लाल रक्त कोशिकाओं के औसत आकार को मापता है।"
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
        "explanation_hi": (
            "एमसीएच (MCH) एक लाल रक्त कोशिका में मौजूद हीमोग्लोबिन की औसत मात्रा "
            "को मापता है।"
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
        "explanation_hi": (
            "एमसीएचसी (MCHC) लाल रक्त कोशिकाओं के भीतर हीमोग्लोबिन की औसत सघनता "
            "को मापता है।"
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
        "explanation_hi": (
            "आरडीडब्ल्यू (RDW) यह मापता है कि आपकी लाल रक्त कोशिकाओं के आकार में "
            "कितनी विविधता है।"
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/rdw-red-cell-distribution-width/",
    },
    {
        "canonical_name": "Total cholesterol",
        "aliases": ["total cholesterol", "cholesterol total", "cholesterol", "serum cholesterol"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": (
            "Total cholesterol measures the overall amount of cholesterol—a waxy, "
            "fat-like substance—circulating in your blood."
        ),
        "explanation_hi": (
            "टोटल कोलेस्ट्रॉल आपके रक्त में घूमने वाले कुल कोलेस्ट्रॉल (एक मोम जैसा "
            "वसा पदार्थ) की मात्रा मापता है।"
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
        "explanation_hi": (
            "एलडीएल (LDL) कोलेस्ट्रॉल रक्त वसा का एक प्रकार है जो ऊतकों तक कोलेस्ट्रॉल "
            "ले जाता है और रक्त वाहिकाओं की दीवारों में जमा हो सकता है।"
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
        "explanation_hi": (
            "एचडीएल (HDL) कोलेस्ट्रॉल रक्त वसा का एक प्रकार है जो अतिरिक्त कोलेस्ट्रॉल को "
            "ऊतकों से वापस लिवर तक ले जाने में मदद करता है।"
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
        "explanation_hi": (
            "ट्राइग्लिसराइड्स रक्त में पाया जाने वाला एक प्रकार का वसा है जिसका उपयोग "
            "शरीर भोजन से प्राप्त ऊर्जा को संग्रहीत करने के लिए करता है।"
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
        "explanation_hi": (
            "ग्लूकोज आपके रक्त में मौजूद मुख्य शर्करा है और शरीर की कोशिकाओं के लिए "
            "ऊर्जा का प्रमुख स्रोत है।"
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
        "explanation_hi": (
            "क्रिएटिनिन सामान्य मांसपेशियों के टूटने से बनने वाला एक प्राकृतिक अपशिष्ट "
            "पदार्थ है जिसे स्वस्थ गुर्दे रक्त से छानकर बाहर निकालते हैं।"
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/creatinine-test/",
    },
    {
        "canonical_name": "HbA1c",
        "aliases": ["hba1c", "a1c", "glycated hemoglobin", "glycosylated hemoglobin"],
        "expected_units": ["%", "mmol/mol"],
        "explanation": (
            "HbA1c measures your average blood glucose (sugar) level over approximately "
            "the past 2 to 3 months."
        ),
        "explanation_hi": (
            "HbA1c पिछले लगभग 2 से 3 महीनों के दौरान आपके रक्त शर्करा (ग्लूकोज) के "
            "औसत स्तर को मापता है।"
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/hemoglobin-a1c-hba1c-test/",
    },
    {
        "canonical_name": "TSH",
        "aliases": ["tsh", "thyroid stimulating hormone"],
        "expected_units": ["miu/l", "uiu/ml", "mu/l"],
        "explanation": (
            "Thyroid-stimulating hormone (TSH) helps regulate how much thyroid hormone "
            "your thyroid gland produces."
        ),
        "explanation_hi": (
            "थायरॉइड-स्टिमुलेटिंग हार्मोन (TSH) यह नियंत्रित करने में मदद करता है कि "
            "थायरॉइड ग्रंथि कितना थायरॉइड हार्मोन बनाती है।"
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/tsh-thyroid-stimulating-hormone-test/",
    },
    {
        "canonical_name": "Free T4",
        "aliases": ["free t4", "ft4", "free thyroxine"],
        "expected_units": ["ng/dl", "pmol/l"],
        "explanation": (
            "Free T4 measures the unbound form of thyroxine hormone circulating in your "
            "blood, which helps regulate metabolism."
        ),
        "explanation_hi": (
            "फ्री T4 रक्त में मौजूद थायरॉक्सिन हार्मोन के स्वतंत्र रूप को मापता है, जो "
            "शरीर के चयापचय (मेटाबॉलिज्म) को नियंत्रित करने में मदद करता है।"
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/thyroxine-t4-test/",
    },
    {
        "canonical_name": "Vitamin D",
        "aliases": ["vitamin d", "25-oh vitamin d", "25-hydroxy vitamin d", "vit d"],
        "expected_units": ["ng/ml", "nmol/l"],
        "explanation": (
            "Vitamin D testing measures the level of 25-hydroxyvitamin D in your blood, "
            "a nutrient involved in calcium absorption and bone health."
        ),
        "explanation_hi": (
            "विटामिन D परीक्षण रक्त में 25-हाइड्रॉक्सीविटामिन D के स्तर को मापता है, जो "
            "कैल्शियम अवशोषण और हड्डियों के स्वास्थ्य में सहायक पोषक तत्व है।"
        ),
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/vitamin-d-test/",
    },
]

# Build fast case-insensitive lookup index
_ALIAS_INDEX: Dict[str, Dict] = {}
for _entry in TESTS_KNOWLEDGE:
    for _alias in _entry["aliases"]:
        _ALIAS_INDEX[_alias.strip().lower()] = _entry


def lookup_test(test_name: Optional[str]) -> Optional[Dict]:
    """Look up a test by exact case-insensitive alias match."""
    if not test_name or not isinstance(test_name, str):
        return None
    normalized = " ".join(test_name.strip().lower().split())
    return _ALIAS_INDEX.get(normalized)


# Fixed, neutral doctor-question templates (English + Hindi)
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

STATUS_SPECIFIC_QUESTIONS_HI: Dict[str, List[str]] = {
    "Within range": [
        "मेरे समग्र स्वास्थ्य के संदर्भ में इस परिणाम का क्या अर्थ है?",
        "क्या इस परिणाम के साथ किसी अन्य बात पर ध्यान देने की आवश्यकता है?",
    ],
    "Below range": [
        "मेरे लिए इस परिणाम का क्या अर्थ है?",
        "इस जांच के लिए कौन सी संदर्भ सीमा लागू होती है, और कम रीडिंग के क्या कारण हो सकते हैं?",
        "क्या इस जांच को दोहराना या अन्य परिणामों के साथ देखना उपयोगी होगा?",
    ],
    "Above range": [
        "मेरे लिए इस परिणाम का क्या अर्थ है?",
        "इस जांच के लिए कौन सी संदर्भ सीमा लागू होती है, और अधिक रीडिंग के क्या कारण हो सकते हैं?",
        "मुझे इस माप को अपने अन्य परिणामों के साथ कैसे समझना चाहिए?",
    ],
    "Couldn't compare": [
        "इस जांच के लिए कौन सी संदर्भ सीमा लागू होती है?",
        "क्या आप इस माप को समझने में मेरी मदद कर सकते हैं?",
    ],
}


def get_test_questions(status: str) -> List[str]:
    """Return fixed, neutral English discussion questions for a comparison status."""
    return list(STATUS_SPECIFIC_QUESTIONS.get(status, GENERAL_DOCTOR_QUESTIONS[:2]))


def get_test_questions_hi(status: str) -> List[str]:
    """Return fixed, neutral Hindi discussion questions for a comparison status."""
    return list(STATUS_SPECIFIC_QUESTIONS_HI.get(status, STATUS_SPECIFIC_QUESTIONS_HI["Couldn't compare"]))


def get_report_doctor_questions(counts: Dict[str, int]) -> List[str]:
    """Select neutral English doctor questions tailored to report counts."""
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


def get_report_doctor_questions_hi(counts: Dict[str, int]) -> List[str]:
    """Select neutral Hindi doctor questions tailored to report counts."""
    questions = [
        "मेरे समग्र स्वास्थ्य के संदर्भ में इन परिणामों का क्या अर्थ है?",
        "इनमें से किन परिणामों पर हमें सबसे पहले चर्चा करनी चाहिए?",
    ]
    if counts.get("Below range", 0) > 0 or counts.get("Above range", 0) > 0:
        questions.append(
            "संदर्भ सीमा से बाहर के मानों के क्या संभावित कारण हो सकते हैं, और क्या किसी जांच को दोहराना चाहिए?"
        )
    if counts.get("Couldn't compare", 0) > 0:
        questions.append(
            "जिन मापों की स्वचालित तुलना नहीं हो सकी, उनके लिए कौन सी संदर्भ सीमा लागू होती है?"
        )
    questions.append("मुझे इन मापों को अपने अन्य परिणामों के साथ मिलाकर कैसे समझना चाहिए?")
    return questions


# Deterministic educational test-group relationships (non-diagnostic)
TEST_RELATIONSHIPS: List[Dict] = [
    {
        "id": "rbc_group",
        "members": {"Hemoglobin", "RBC", "Hematocrit", "MCV", "MCH", "MCHC", "RDW"},
        "title": "Red Blood Cell & Hemoglobin Measurements",
        "title_hi": "लाल रक्त कोशिका और हीमोग्लोबिन माप",
        "description": (
            "Hemoglobin, RBC count, hematocrit, and red cell indices (such as MCV) are "
            "commonly reviewed together to describe red blood cell quantity, size, and oxygen-carrying capacity."
        ),
        "description_hi": (
            "हीमोग्लोबिन, RBC काउंट, हेमटोक्रिट और MCV जैसे मापों को अक्सर एक साथ देखा जाता है "
            "ताकि लाल रक्त कोशिकाओं की संख्या, आकार और ऑक्सीजन ले जाने की क्षमता को समझा जा सके।"
        ),
        "question": "How should I understand these red blood cell measurements together?",
        "question_hi": "मुझे इन लाल रक्त कोशिका मापों को एक साथ कैसे समझना चाहिए?",
    },
    {
        "id": "lipid_group",
        "members": {"Total cholesterol", "LDL", "HDL", "Triglycerides"},
        "title": "Lipid & Cholesterol Panel",
        "title_hi": "लिपिड और कोलेस्ट्रॉल पैनल",
        "description": (
            "Total cholesterol, LDL, HDL, and triglycerides are grouped together in a lipid panel "
            "to describe different types of fats circulating in the bloodstream."
        ),
        "description_hi": (
            "टोटल कोलेस्ट्रॉल, LDL, HDL और ट्राइग्लिसराइड्स को लिपिड पैनल में एक साथ देखा जाता है "
            "ताकि रक्त में मौजूद विभिन्न प्रकार के वसा (लिपिड) को समझा जा सके।"
        ),
        "question": "How do these cholesterol and triglyceride measurements relate to each other?",
        "question_hi": "ये कोलेस्ट्रॉल और ट्राइग्लिसराइड माप एक-दूसरे से कैसे संबंधित हैं?",
    },
    {
        "id": "glucose_hba1c",
        "members": {"Glucose", "HbA1c"},
        "title": "Blood Glucose & HbA1c",
        "title_hi": "रक्त शर्करा (ग्लूकोज) और HbA1c",
        "description": (
            "Blood glucose reflects your blood sugar level at a single point in time, while HbA1c "
            "reflects an approximate 2-to-3-month average."
        ),
        "description_hi": (
            "रक्त ग्लूकोज किसी एक समय पर रक्त शर्करा का स्तर दर्शाता है, जबकि HbA1c लगभग 2 से 3 "
            "महीनों के औसत स्तर को दर्शाता है।"
        ),
        "question": "How should I understand my glucose and HbA1c measurements together?",
        "question_hi": "मुझे अपने ग्लूकोज और HbA1c मापों को एक साथ कैसे समझना चाहिए?",
    },
    {
        "id": "thyroid_group",
        "members": {"TSH", "Free T4"},
        "title": "Thyroid Hormone Measurements",
        "title_hi": "थायरॉइड हार्मोन माप",
        "description": (
            "TSH and Free T4 are commonly reviewed together to see how the pituitary signal (TSH) "
            "and circulating thyroid hormone (Free T4) align."
        ),
        "description_hi": (
            "TSH और फ्री T4 को अक्सर एक साथ देखा जाता है ताकि पिट्यूटरी संकेत (TSH) और रक्त में "
            "मौजूद थायरॉइड हार्मोन (फ्री T4) के संतुलन को समझा जा सके।"
        ),
        "question": "How should I understand my TSH and Free T4 measurements together?",
        "question_hi": "मुझे अपने TSH और फ्री T4 मापों को एक साथ कैसे समझना चाहिए?",
    },
]


def find_test_relationships(canonical_names: List[str]) -> List[Dict]:
    """Return educational test-group relationships where >= 2 group tests are present."""
    present = {name for name in canonical_names if name}
    matched: List[Dict] = []
    for rel in TEST_RELATIONSHIPS:
        overlap = sorted(present & rel["members"])
        if len(overlap) >= 2:
            matched.append(
                {
                    "id": rel["id"],
                    "title": rel["title"],
                    "title_hi": rel["title_hi"],
                    "description": rel["description"],
                    "description_hi": rel["description_hi"],
                    "question": rel["question"],
                    "question_hi": rel["question_hi"],
                    "matched_tests": overlap,
                }
            )
    return matched
