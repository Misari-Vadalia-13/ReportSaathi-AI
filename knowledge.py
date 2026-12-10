"""Medical knowledge dictionary for ReportSaathi AI.

Provides plain-English and Hindi educational explanations, unit aliases,
authoritative MedlinePlus links, neutral doctor questions, and deterministic
educational test-group relationships. Never provides diagnoses or treatment advice.
"""

import re
from typing import Dict, List, Optional


def _normalize_test_key(name: str) -> str:
    """Conservatively normalize punctuation (periods, extra spaces) without merging distinct tests."""
    cleaned = name.strip().lower()
    cleaned = cleaned.replace(".", "")
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned


TESTS_KNOWLEDGE: List[Dict] = [
    # --- Complete Blood Count (CBC) ---
    {
        "canonical_name": "Hemoglobin",
        "aliases": ["hemoglobin", "haemoglobin", "hb", "hgb", "hb%"],
        "expected_units": ["g/dl", "gm/dl", "g%", "gm%"],
        "explanation": "Hemoglobin is a protein in red blood cells that carries oxygen from your lungs to tissues throughout your body.",
        "explanation_hi": "हीमोग्लोबिन लाल रक्त कोशिकाओं में मौजूद एक प्रोटीन है जो फेफड़ों से शरीर के अन्य हिस्सों तक ऑक्सीजन पहुँचाता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/hemoglobin-test/",
    },
    {
        "canonical_name": "RBC",
        "aliases": ["rbc", "rbc count", "total rbc count", "red blood cell", "red blood cells", "red blood cell count", "erythrocyte count"],
        "expected_units": ["10^6/ul", "10^12/l", "x10^12/l", "mill/cumm", "millions/ul", "m/ul"],
        "explanation": "Red blood cell (RBC) count measures the number of red blood cells in a sample of blood, which transport oxygen around the body.",
        "explanation_hi": "आरबीसी (लाल रक्त कोशिका) काउंट रक्त में लाल रक्त कोशिकाओं की संख्या मापता है, जो शरीर में ऑक्सीजन ले जाती हैं।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/red-blood-cell-rbc-count/",
    },
    {
        "canonical_name": "WBC",
        "aliases": [
            "wbc", "wbc count", "total wbc count", "white blood cell", "white blood cells",
            "white blood cell count", "tlc", "total leucocyte count", "total leukocyte count",
            "leukocyte count", "leucocyte count",
        ],
        "expected_units": ["/cumm", "/ul", "cells/ul", "10^3/ul", "10^9/l", "x10^9/l"],
        "explanation": "White blood cell (WBC) count measures the number of white blood cells, which are part of the immune system that helps defend against infection.",
        "explanation_hi": "डब्ल्यूबीसी (श्वेत रक्त कोशिका) काउंट रक्त में श्वेत रक्त कोशिकाओं की संख्या मापता है, जो शरीर की प्रतिरक्षा प्रणाली का हिस्सा हैं।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/white-blood-count-wbc/",
    },
    {
        "canonical_name": "Platelets",
        "aliases": ["platelets", "platelet count", "plt", "thrombocyte count"],
        "expected_units": ["/cumm", "/ul", "10^3/ul", "10^9/l", "x10^9/l", "lakhs/cumm"],
        "explanation": "Platelets are tiny blood cell fragments that help blood clot to slow or stop bleeding when a blood vessel is injured.",
        "explanation_hi": "प्लेटलेट्स रक्त में छोटे कण होते हैं जो चोट लगने पर रक्त का थक्का जमाकर रक्तस्राव रोकने में मदद करते हैं।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/platelet-tests/",
    },
    {
        "canonical_name": "Hematocrit",
        "aliases": ["hematocrit", "haematocrit", "hct", "pcv", "pcv (hct)", "packed cell volume", "hematocrit (pcv)"],
        "expected_units": ["%"],
        "explanation": "Hematocrit (also called PCV) measures the percentage of your total blood volume that is made up of red blood cells.",
        "explanation_hi": "हेमटोक्रिट (जिसे PCV भी कहते हैं) यह मापता है कि आपके कुल रक्त आयतन का कितना प्रतिशत हिस्सा लाल रक्त कोशिकाओं से बना है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/hematocrit-test/",
    },
    {
        "canonical_name": "MCV",
        "aliases": ["mcv", "mean corpuscular volume"],
        "expected_units": ["fl"],
        "explanation": "Mean corpuscular volume (MCV) measures the average size of your red blood cells.",
        "explanation_hi": "एमसीवी (MCV) आपकी लाल रक्त कोशिकाओं के औसत आकार को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    {
        "canonical_name": "MCH",
        "aliases": ["mch", "mean corpuscular hemoglobin", "mean corpuscular haemoglobin"],
        "expected_units": ["pg"],
        "explanation": "Mean corpuscular hemoglobin (MCH) measures the average amount of hemoglobin contained in a single red blood cell.",
        "explanation_hi": "एमसीएच (MCH) एक लाल रक्त कोशिका में मौजूद हीमोग्लोबिन की औसत मात्रा को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    {
        "canonical_name": "MCHC",
        "aliases": ["mchc", "mean corpuscular hemoglobin concentration", "mean corpuscular haemoglobin concentration"],
        "expected_units": ["g/dl", "%"],
        "explanation": "Mean corpuscular hemoglobin concentration (MCHC) measures the average concentration of hemoglobin inside your red blood cells.",
        "explanation_hi": "एमसीएचसी (MCHC) लाल रक्त कोशिकाओं के भीतर हीमोग्लोबिन की औसत सघनता को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    {
        "canonical_name": "RDW-CV",
        "aliases": ["rdw-cv", "rdw cv", "rdw", "red cell distribution width", "red cell distribution width - cv"],
        "expected_units": ["%"],
        "explanation": "Red cell distribution width (RDW-CV) measures the percentage variation in the size and volume of your red blood cells.",
        "explanation_hi": "आरडीडब्ल्यू-सीवी (RDW-CV) आपकी लाल रक्त कोशिकाओं के आकार में प्रतिशत विविधता को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/rdw-red-cell-distribution-width/",
    },
    {
        "canonical_name": "RDW-SD",
        "aliases": ["rdw-sd", "rdw sd", "red cell distribution width - sd"],
        "expected_units": ["fl"],
        "explanation": "RDW-SD measures the statistical width (in femtoliters) of the size distribution of your red blood cells.",
        "explanation_hi": "आरडीडब्ल्यू-एसडी (RDW-SD) लाल रक्त कोशिकाओं के आकार वितरण की चौड़ाई (फेम्टोलीटर में) को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/rdw-red-cell-distribution-width/",
    },
    {
        "canonical_name": "Mentzer Index",
        "aliases": ["mentzer index", "mentzer"],
        "expected_units": ["", "ratio", "index"],
        "explanation": "The Mentzer index is a calculated ratio of MCV divided by RBC count, used as an educational red blood cell index.",
        "explanation_hi": "मेंट्ज़र इंडेक्स MCV को RBC काउंट से विभाजित करके निकाला जाने वाला एक अनुपात है, जिसे लाल रक्त कोशिका सूचकांक के रूप में देखा जाता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/",
    },
    # --- Lipid Profile ---
    {
        "canonical_name": "Total cholesterol",
        "aliases": ["total cholesterol", "cholesterol total", "cholesterol", "serum cholesterol"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Total cholesterol measures the overall amount of cholesterol- a waxy, fat-like substance - circulating in your blood.",
        "explanation_hi": "टोटल कोलेस्ट्रॉल आपके रक्त में घूमने वाले कुल कोलेस्ट्रॉल (एक मोम जैसा वसा पदार्थ) की मात्रा मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/cholesterol-levels/",
    },
    {
        "canonical_name": "LDL",
        "aliases": ["ldl", "ldl cholesterol", "ldl-c", "low-density lipoprotein"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Low-density lipoprotein (LDL) cholesterol is a type of blood fat particle that carries cholesterol to tissues and can build up in blood vessel walls.",
        "explanation_hi": "एलडीएल (LDL) कोलेस्ट्रॉल रक्त वसा का एक प्रकार है जो ऊतकों तक कोलेस्ट्रॉल ले जाता है और रक्त वाहिकाओं की दीवारों में जमा हो सकता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/cholesterol-levels/",
    },
    {
        "canonical_name": "HDL",
        "aliases": ["hdl", "hdl cholesterol", "hdl-c", "high-density lipoprotein"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "High-density lipoprotein (HDL) cholesterol is a type of blood fat particle that helps carry excess cholesterol away from tissues back to the liver.",
        "explanation_hi": "एचडीएल (HDL) कोलेस्ट्रॉल रक्त वसा का एक प्रकार है जो अतिरिक्त कोलेस्ट्रॉल को ऊतकों से वापस लिवर तक ले जाने में मदद करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/cholesterol-levels/",
    },
    {
        "canonical_name": "Triglycerides",
        "aliases": ["triglycerides", "triglyceride", "tg", "trigs"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Triglycerides are a type of fat found in the blood that the body uses to store and transport energy from food.",
        "explanation_hi": "ट्राइग्लिसराइड्स रक्त में पाया जाने वाला एक प्रकार का वसा है जिसका उपयोग शरीर भोजन से प्राप्त ऊर्जा को संग्रहीत करने के लिए करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/triglycerides-test/",
    },
    # --- Glucose & Diabetes ---
    {
        "canonical_name": "Glucose",
        "aliases": [
            "glucose", "blood glucose", "fasting glucose", "fasting blood sugar",
            "fbs", "random blood sugar", "rbs", "blood sugar", "plasma glucose", "ppbs",
        ],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Glucose is the main sugar in your blood and serves as a primary source of energy for your body's cells.",
        "explanation_hi": "ग्लूकोज आपके रक्त में मौजूद मुख्य शर्करा है और शरीर की कोशिकाओं के लिए ऊर्जा का प्रमुख स्रोत है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/blood-glucose-test/",
    },
    {
        "canonical_name": "HbA1c",
        "aliases": ["hba1c", "a1c", "glycated hemoglobin", "glycosylated hemoglobin"],
        "expected_units": ["%", "mmol/mol"],
        "explanation": "HbA1c measures your average blood glucose (sugar) level over approximately the past 2 to 3 months.",
        "explanation_hi": "HbA1c पिछले लगभग 2 से 3 महीनों के दौरान आपके रक्त शर्करा (ग्लूकोज) के औसत स्तर को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/hemoglobin-a1c-hba1c-test/",
    },
    # --- Thyroid ---
    {
        "canonical_name": "TSH",
        "aliases": ["tsh", "thyroid stimulating hormone", "tsh (ultrasensitive)", "ultrasensitive tsh"],
        "expected_units": ["miu/l", "uiu/ml", "mu/l"],
        "explanation": "Thyroid-stimulating hormone (TSH) helps regulate how much thyroid hormone your thyroid gland produces.",
        "explanation_hi": "थायरॉइड-स्टिमुलेटिंग हार्मोन (TSH) यह नियंत्रित करने में मदद करता है कि थायरॉइड ग्रंथि कितना थायरॉइड हार्मोन बनाती है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/tsh-thyroid-stimulating-hormone-test/",
    },
    {
        "canonical_name": "Free T4",
        "aliases": ["free t4", "ft4", "free thyroxine"],
        "expected_units": ["ng/dl", "pmol/l"],
        "explanation": "Free T4 measures the unbound form of thyroxine hormone circulating in your blood, which helps regulate metabolism.",
        "explanation_hi": "फ्री T4 रक्त में मौजूद थायरॉक्सिन हार्मोन के स्वतंत्र रूप को मापता है, जो शरीर के चयापचय को नियंत्रित करने में मदद करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/thyroxine-t4-test/",
    },
    {
        "canonical_name": "Total T4",
        "aliases": ["total t4", "t4", "thyroxine", "serum thyroxine"],
        "expected_units": ["ug/dl", "nmol/l"],
        "explanation": "Total T4 measures both bound and unbound thyroxine hormone circulating in your blood.",
        "explanation_hi": "टोटल T4 रक्त में मौजूद बंधे और स्वतंत्र दोनों प्रकार के थायरॉक्सिन हार्मोन की कुल मात्रा मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/thyroxine-t4-test/",
    },
    # --- Vitamins & Minerals ---
    {
        "canonical_name": "Vitamin D",
        "aliases": ["vitamin d", "vit d", "vit d (25-oh)", "25-oh vitamin d", "25-hydroxy vitamin d", "25 hydroxy vitamin d"],
        "expected_units": ["ng/ml", "nmol/l"],
        "explanation": "Vitamin D testing measures the level of 25-hydroxyvitamin D in your blood, a nutrient involved in calcium absorption and bone health.",
        "explanation_hi": "विटामिन D परीक्षण रक्त में 25-हाइड्रॉक्सीविटामिन D के स्तर को मापता है, जो कैल्शियम अवशोषण और हड्डियों के स्वास्थ्य में सहायक पोषक तत्व है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/vitamin-d-test/",
    },
    {
        "canonical_name": "Vitamin B12",
        "aliases": ["vitamin b12", "vitamin b12 level", "vit b12", "b12", "cobalamin"],
        "expected_units": ["pg/ml", "pmol/l"],
        "explanation": "Vitamin B12 testing measures the amount of vitamin B12 in your blood, which supports nerve function and red blood cell production.",
        "explanation_hi": "विटामिन B12 परीक्षण रक्त में विटामिन B12 की मात्रा मापता है, जो तंत्रिका कार्य और लाल रक्त कोशिकाओं के निर्माण में मदद करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/vitamin-b-test/",
    },
    {
        "canonical_name": "Total Calcium",
        "aliases": ["total calcium", "serum calcium (total)", "serum calcium", "calcium"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Total calcium measures the overall amount of calcium in your blood, which supports bone structure, nerves, and muscles.",
        "explanation_hi": "टोटल कैल्शियम आपके रक्त में कैल्शियम की कुल मात्रा मापता है, जो हड्डियों, नसों और मांसपेशियों के कार्य में सहायक है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/calcium-blood-test/",
    },
    {
        "canonical_name": "Ionized Calcium",
        "aliases": ["ionized calcium", "free calcium"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Ionized calcium measures the active, unbound calcium circulating in your blood.",
        "explanation_hi": "आयनाइज्ड कैल्शियम रक्त में मौजूद सक्रिय, स्वतंत्र कैल्शियम की मात्रा को मापता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/calcium-blood-test/",
    },
    # --- Kidney Function & Electrolytes ---
    {
        "canonical_name": "Creatinine",
        "aliases": ["creatinine", "serum creatinine", "creat", "scr"],
        "expected_units": ["mg/dl", "umol/l"],
        "explanation": "Creatinine is a natural waste product from normal muscle breakdown that healthy kidneys filter out of the blood.",
        "explanation_hi": "क्रिएटिनिन सामान्य मांसपेशियों के टूटने से बनने वाला एक प्राकृतिक अपशिष्ट पदार्थ है जिसे स्वस्थ गुर्दे रक्त से छानकर बाहर निकालते हैं।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/creatinine-test/",
    },
    {
        "canonical_name": "BUN",
        "aliases": ["bun", "blood urea nitrogen", "urea nitrogen"],
        "expected_units": ["mg/dl", "mmol/l"],
        "explanation": "Blood urea nitrogen (BUN) measures the amount of urea nitrogen in your blood, a waste product filtered by the kidneys.",
        "explanation_hi": "ब्लड यूरिया नाइट्रोजन (BUN) रक्त में यूरिया नाइट्रोजन की मात्रा मापता है, जिसे गुर्दे छानकर बाहर निकालते हैं।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/bun-blood-urea-nitrogen/",
    },
    {
        "canonical_name": "Uric Acid",
        "aliases": ["uric acid", "serum uric acid"],
        "expected_units": ["mg/dl", "umol/l"],
        "explanation": "Uric acid is a normal waste product formed when the body breaks down purines found in cells and some foods.",
        "explanation_hi": "यूरिक एसिड एक सामान्य अपशिष्ट पदार्थ है जो शरीर में प्यूरीन के टूटने पर बनता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/uric-acid-test/",
    },
    {
        "canonical_name": "Sodium",
        "aliases": ["sodium", "serum sodium", "na", "na+"],
        "expected_units": ["meq/l", "mmol/l"],
        "explanation": "Sodium is an electrolyte that helps regulate fluid balance, nerve signaling, and muscle function.",
        "explanation_hi": "सोडियम एक इलेक्ट्रोलाइट है जो शरीर में तरल संतुलन, तंत्रिका संकेतों और मांसपेशियों के कार्य को नियंत्रित करने में मदद करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/sodium-blood-test/",
    },
    {
        "canonical_name": "Potassium",
        "aliases": ["potassium", "serum potassium", "k", "k+"],
        "expected_units": ["meq/l", "mmol/l"],
        "explanation": "Potassium is an electrolyte that helps cells, nerves, and muscles - including the heart - function normally.",
        "explanation_hi": "पोटैशियम एक इलेक्ट्रोलाइट है जो कोशिकाओं, नसों और हृदय सहित मांसपेशियों के सामान्य कार्य में मदद करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/potassium-blood-test/",
    },
    # --- Liver Function & Inflammatory Markers ---
    {
        "canonical_name": "ALT",
        "aliases": ["alt", "sgpt", "alanine aminotransferase"],
        "expected_units": ["u/l", "iu/l"],
        "explanation": "Alanine aminotransferase (ALT / SGPT) is an enzyme found primarily in liver cells.",
        "explanation_hi": "एलानिन एमिनोट्रांस्फरेज़ (ALT / SGPT) मुख्य रूप से लिवर की कोशिकाओं में पाया जाने वाला एक एंजाइम है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/alt-blood-test/",
    },
    {
        "canonical_name": "AST",
        "aliases": ["ast", "sgot", "aspartate aminotransferase"],
        "expected_units": ["u/l", "iu/l"],
        "explanation": "Aspartate aminotransferase (AST / SGOT) is an enzyme found in the liver, muscles, and other tissues.",
        "explanation_hi": "एस्पार्टेट एमिनोट्रांस्फरेज़ (AST / SGOT) लिवर, मांसपेशियों और अन्य ऊतकों में पाया जाने वाला एक एंजाइम है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/ast-test/",
    },
    {
        "canonical_name": "Total Bilirubin",
        "aliases": ["total bilirubin", "bilirubin total", "bilirubin", "serum bilirubin"],
        "expected_units": ["mg/dl", "umol/l"],
        "explanation": "Bilirubin is a yellowish substance produced during the normal breakdown of red blood cells and processed by the liver.",
        "explanation_hi": "बिलीरुबिन एक पीला पदार्थ है जो लाल रक्त कोशिकाओं के सामान्य टूटने के दौरान बनता है और लिवर द्वारा संसाधित होता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/bilirubin-blood-test/",
    },
    {
        "canonical_name": "Albumin",
        "aliases": ["albumin", "serum albumin"],
        "expected_units": ["g/dl", "g/l"],
        "explanation": "Albumin is a protein made by the liver that helps keep fluid inside blood vessels and carries substances through the blood.",
        "explanation_hi": "एल्ब्यूमिन लिवर द्वारा बनाया गया एक प्रोटीन है जो रक्त वाहिकाओं में तरल संतुलन बनाए रखने में मदद करता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/albumin-blood-test/",
    },
    {
        "canonical_name": "CRP",
        "aliases": ["crp", "c-reactive protein", "c reactive protein", "hs-crp"],
        "expected_units": ["mg/l", "mg/dl"],
        "explanation": "C-reactive protein (CRP) is a protein produced by the liver whose blood levels can rise when there is inflammation in the body.",
        "explanation_hi": "सी-रिएक्टिव प्रोटीन (CRP) लिवर द्वारा बनाया गया एक प्रोटीन है जिसका स्तर शरीर में सूजन होने पर बढ़ सकता है।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/c-reactive-protein-crp-test/",
    },
    {
        "canonical_name": "ESR",
        "aliases": ["esr", "erythrocyte sedimentation rate", "sed rate"],
        "expected_units": ["mm/hr", "mm/1sthr"],
        "explanation": "Erythrocyte sedimentation rate (ESR) measures how quickly red blood cells settle in a test tube over one hour.",
        "explanation_hi": "ईएसआर (ESR) यह मापता है कि एक घंटे में टेस्ट ट्यूब के भीतर लाल रक्त कोशिकाएं कितनी तेजी से नीचे बैठती हैं।",
        "source_name": "MedlinePlus",
        "source_url": "https://medlineplus.gov/lab-tests/erythrocyte-sedimentation-rate-esr/",
    },
]

# Build fast normalized lookup index
_ALIAS_INDEX: Dict[str, Dict] = {}
for _entry in TESTS_KNOWLEDGE:
    _ALIAS_INDEX[_normalize_test_key(_entry["canonical_name"])] = _entry
    for _alias in _entry["aliases"]:
        _ALIAS_INDEX[_normalize_test_key(_alias)] = _entry


def lookup_test(test_name: Optional[str]) -> Optional[Dict]:
    """Look up a test by conservative punctuation/case-normalized alias match."""
    if not test_name or not isinstance(test_name, str):
        return None
    return _ALIAS_INDEX.get(_normalize_test_key(test_name))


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
    return list(STATUS_SPECIFIC_QUESTIONS.get(status, GENERAL_DOCTOR_QUESTIONS[:2]))


def get_test_questions_hi(status: str) -> List[str]:
    return list(STATUS_SPECIFIC_QUESTIONS_HI.get(status, STATUS_SPECIFIC_QUESTIONS_HI["Couldn't compare"]))


def get_report_doctor_questions(counts: Dict[str, int]) -> List[str]:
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


TEST_RELATIONSHIPS: List[Dict] = [
    {
        "id": "rbc_group",
        "members": {"Hemoglobin", "RBC", "Hematocrit", "MCV", "MCH", "MCHC", "RDW-CV", "RDW-SD", "Mentzer Index"},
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
        "members": {"TSH", "Free T4", "Total T4"},
        "title": "Thyroid Hormone Measurements",
        "title_hi": "थायरॉइड हार्मोन माप",
        "description": (
            "TSH and thyroid hormone measurements (such as Free T4 or Total T4) are commonly reviewed "
            "together to see how the pituitary signal and circulating thyroid hormone align."
        ),
        "description_hi": (
            "TSH और थायरॉइड हार्मोन माप (जैसे फ्री T4 या टोटल T4) को अक्सर एक साथ देखा जाता है ताकि "
            "पिट्यूटरी संकेत और रक्त में मौजूद थायरॉइड हार्मोन के संतुलन को समझा जा सके।"
        ),
        "question": "How should I understand my TSH and thyroid hormone measurements together?",
        "question_hi": "मुझे अपने TSH और थायरॉइड हार्मोन मापों को एक साथ कैसे समझना चाहिए?",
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
