/**
 * ReportSaathi AI - Frontend Controller
 * Security: All untrusted text is rendered using textContent or input.value.
 * Never uses innerHTML for extracted, sample, or API data.
 */

(function () {
  "use strict";

  const MAX_BYTES = 4 * 1024 * 1024;
  const ALLOWED_TYPES = new Set(["application/pdf", "image/png", "image/jpeg"]);
  const ALLOWED_EXT_RE = /\.(pdf|png|jpe?g)$/i;

  const I18N = {
    en: {
      brandTagline: "Understand your report. Ask better questions.",
      stepUpload: "Upload",
      stepVerify: "Verify",
      stepUnderstand: "Understand",
      uploadHeading: "Your health report, simplified.",
      heroSubtitle:
        "Upload a fictional lab report (PDF or image) or enter values manually to see plain-English explanations, range comparisons against your report's printed ranges, and neutral questions for your doctor.",
      privacyTitle: "Privacy & Demo Notice:",
      privacyBody:
        "Demo mode: Upload fictional reports only. Selected documents are sent to Google's Gemini API for processing. Do not upload real patient information.",
      privacySubtext:
        "ReportSaathi AI does not permanently save uploaded reports to disk or a database (temporary request buffering may occur during processing). Data handling by external AI providers depends on their applicable policies and service tier.",
      dropTitle: "Drag and drop your fictional report here",
      dropHint: "Supports PDF, PNG, JPEG \u2022 Maximum file size: 4 MB",
      browseBtn: "Browse files",
      consentLabel:
        "I confirm this is a fictional/educational report and consent to sending it to Google's Gemini API for text extraction.",
      extractBtn: "Extract & Continue",
      manualBtn: "Enter values manually",
      presetLabel: "Or try an instant fictional sample preset (no AI call required):",
      presetCbc: "Sample 1: Complete Blood Count (CBC)",
      presetLipid: "Sample 2: Glucose & Lipid Panel",
      presetThyroid: "Sample 3: Thyroid & Wellness",
      verifyHeading: "Verify report details",
      verifySubtitle:
        "Compare extracted values against your report. Fix any highlighted or missing fields before analyzing.",
      backBtn: "Back",
      originalReportTitle: "Original Report",
      openPreviewLink: "Open preview in new tab",
      manualPreviewText: "No document uploaded (Manual Entry Mode).",
      testValuesTitle: "Test Values",
      addRowBtn: "+ Add row",
      verifyWarning: "Fields highlighted in amber are missing, ambiguous, or need your review.",
      thTestName: "Test name",
      thValue: "Value",
      thUnit: "Unit",
      thPrintedRange: "Printed reference range",
      verifyCheckLabel:
        "I have reviewed the test names, values, units, and printed reference ranges above.",
      analyzeBtn: "Confirm and analyze",
      resultsHeading: "Your Report Summary",
      resultsSubtitle:
        "Educational breakdown based on your verified values and printed reference ranges.",
      editValuesBtn: "Edit values",
      printBtn: "Print / Save PDF",
      deleteDataBtn: "Delete My Data",
      cardWithin: "Within range",
      cardBelow: "Below range",
      cardAbove: "Above range",
      cardUnknown: "Couldn't compare",
      overviewTitle: "Overview",
      breakdownTitle: "Test-by-Test Breakdown",
      breakdownHint: "Click any test row to expand plain-English explanations and questions.",
      sortLabel: "Show out-of-range results first",
      thTest: "Test",
      thResult: "Result",
      thUnitCol: "Unit",
      thRange: "Printed Reference Range",
      thVisual: "Range Indicator",
      thStatus: "Comparison Status",
      thDetails: "Details",
      relationshipsTitle: "How These Tests Connect",
      relationshipsHint:
        "Educational context on how related measurements in this report are commonly viewed together (not a diagnosis).",
      questionsTitle: "Questions You Can Ask Your Doctor",
      questionsHint: "Neutral discussion prompts to help you prepare for your appointment.",
      copySummaryBtn: "Copy Doctor Summary",
      disclaimerTitle: "Medical Disclaimer:",
      disclaimer:
        "ReportSaathi AI is an educational demonstration and does not provide medical diagnoses, prescriptions, treatment recommendations or clinical decisions. Please discuss your results with a qualified healthcare professional.",
      deletionTitle: "Data Handling Note:",
      deletionNote:
        "Clicking Delete My Data clears all files, values, and results held in this application and your browser. If a document was sent to Google's Gemini API, clearing local data cannot guarantee deletion of information already transmitted to Google.",
      explainBtn: "Explain",
      hideBtn: "Hide",
      whatMeasures: "What does this test measure?",
      whatStatusMeans: "What does the comparison status mean?",
      whatAskDoctor: "What can I ask my doctor?",
      visualUnavailable: "Visual bar unavailable",
      matchedPrefix: "Matched: ",
      reasonPrefix: "Reason: ",
      sourcePrefix: "Source: ",
      selectedPrefix: "Selected: ",
      removeRowLabel: "Remove row",
      errUnsupportedFile: "Unsupported file type. Please choose a PDF, PNG, or JPEG file.",
      errFileTooLarge: "File is too large. Maximum allowed size is 4 MB.",
      errExtractionFailed: "Extraction failed. You can enter values manually instead.",
      errNoTestsDetected: "No laboratory tests were detected in this document. You can add rows manually.",
      errNetworkExtract: "Network error while extracting document. You can use manual entry instead.",
      errSampleLoad: "Could not load sample report.",
      errAnalyzeFailed: "Analysis failed. Please check your entries.",
      errNetworkAnalyze: "Network error while analyzing results.",
      errNoGeminiKey:
        "Gemini API key is not configured on this server yet. Add GEMINI_API_KEY to .env for PDF/image extraction, or use the fictional sample presets / manual entry.",
      clearedMsg: "All report data held in this application and browser has been cleared.",
      copiedMsg: "Doctor summary copied to clipboard.",
      copyFallbackMsg: "Summary ready - press Ctrl+C if needed.",
      summaryTitle: "ReportSaathi AI — Doctor Consultation Summary",
      summaryOutOfRange: "Out-of-range measurements:",
      summaryUnknown: "Measurements that could not be compared:",
      summaryQuestions: "Questions to discuss with my doctor:",
      summaryNone: "- None",
      summaryPrintedRange: "Printed range: ",
      stageValidating: "Validating selected file...",
      stageReading: "Reading report using Gemini (this may take several seconds). Please keep this page open.",
      stagePreparing: "Preparing extracted information for verification...",
      stageAnalyzing: "Comparing supplied reference ranges and preparing explanations...",
      statusLabels: {
        "Within range": "Within range",
        "Below range": "Below range",
        "Above range": "Above range",
        "Couldn't compare": "Couldn't compare",
      },
      statusMeanings: {
        "Within range": "This value falls inside the reference range printed on the report.",
        "Below range":
          "This value is lower than the reference range printed on the report. A doctor can explain what this means for you.",
        "Above range":
          "This value is higher than the reference range printed on the report. A doctor can explain what this means for you.",
        "Couldn't compare": "A comparison could not be made with the provided information.",
      },
      hiUnavailable: "इस भाषा में व्याख्या उपलब्ध नहीं है। (Explanation unavailable in Hindi.)",
      enUnavailable: "Explanation unavailable.",
      aiGeneratedBadge: "AI-generated educational summary (not professionally reviewed)",
    },
    hi: {
      brandTagline: "अपनी रिपोर्ट समझें। बेहतर प्रश्न पूछें।",
      stepUpload: "अपलोड",
      stepVerify: "सत्यापित करें",
      stepUnderstand: "समझें",
      uploadHeading: "आपकी स्वास्थ्य रिपोर्ट, सरल भाषा में।",
      heroSubtitle:
        "काल्पनिक लैब रिपोर्ट (PDF या चित्र) अपलोड करें या स्वयं मान दर्ज करें, ताकि सरल व्याख्या, रिपोर्ट की मुद्रित सीमाओं से तुलना और डॉक्टर से पूछने के लिए तटस्थ प्रश्न देख सकें।",
      privacyTitle: "गोपनीयता और डेमो सूचना:",
      privacyBody:
        "डेमो मोड: केवल काल्पनिक रिपोर्ट ही अपलोड करें। चयनित दस्तावेज़ प्रोसेसिंग के लिए Google के Gemini API को भेजे जाते हैं। वास्तविक रोगी जानकारी अपलोड न करें।",
      privacySubtext:
        "ReportSaathi AI अपलोड की गई रिपोर्ट को डिस्क या डेटाबेस में स्थायी रूप से सहेजता नहीं है (प्रोसेसिंग के दौरान अस्थायी बफरिंग हो सकती है)। बाहरी AI प्रदाता द्वारा डेटा प्रबंधन उनकी नीतियों पर निर्भर करता है।",
      dropTitle: "अपनी काल्पनिक रिपोर्ट यहाँ खींचें और छोड़ें",
      dropHint: "PDF, PNG, JPEG समर्थित • अधिकतम फ़ाइल आकार: 4 MB",
      browseBtn: "फ़ाइलें चुनें",
      consentLabel:
        "मैं पुष्टि करता/करती हूँ कि यह एक काल्पनिक/शैक्षिक रिपोर्ट है और टेक्स्ट निकालने के लिए इसे Google के Gemini API को भेजने की सहमति देता/देती हूँ।",
      extractBtn: "निकालें और आगे बढ़ें",
      manualBtn: "स्वयं मान दर्ज करें",
      presetLabel: "या तुरंत एक काल्पनिक नमूना रिपोर्ट आज़माएँ (बिना AI कॉल के):",
      presetCbc: "नमूना 1: कम्प्लीट ब्लड काउंट (CBC)",
      presetLipid: "नमूना 2: ग्लूकोज और लिपिड पैनल",
      presetThyroid: "नमूना 3: थायरॉइड और सामान्य स्वास्थ्य",
      verifyHeading: "रिपोर्ट विवरण सत्यापित करें",
      verifySubtitle:
        "अपनी मूल रिपोर्ट से निकाले गए मानों का मिलान करें। विश्लेषण से पहले हाइलाइट किए गए या छूटे हुए फ़ील्ड सुधारें।",
      backBtn: "वापस",
      originalReportTitle: "मूल रिपोर्ट",
      openPreviewLink: "नए टैब में पूर्वावलोकन खोलें",
      manualPreviewText: "कोई दस्तावेज़ अपलोड नहीं किया गया (मैनुअल प्रविष्टि मोड)।",
      testValuesTitle: "जांच के मान",
      addRowBtn: "+ पंक्ति जोड़ें",
      verifyWarning: "पीले रंग में हाइलाइट किए गए फ़ील्ड अधूरे, अस्पष्ट या समीक्षा के लिए चिह्नित हैं।",
      thTestName: "जांच का नाम",
      thValue: "मान",
      thUnit: "इकाई",
      thPrintedRange: "मुद्रित संदर्भ सीमा",
      verifyCheckLabel:
        "मैंने ऊपर दिए गए जांच के नाम, मान, इकाइयाँ और मुद्रित संदर्भ सीमाएँ देख ली हैं।",
      analyzeBtn: "पुष्टि करें और विश्लेषण करें",
      resultsHeading: "आपकी रिपोर्ट का सारांश",
      resultsSubtitle: "आपके सत्यापित मानों और मुद्रित संदर्भ सीमाओं पर आधारित शैक्षिक विवरण।",
      editValuesBtn: "मान संपादित करें",
      printBtn: "प्रिंट / PDF सहेजें",
      deleteDataBtn: "मेरा डेटा हटाएं",
      cardWithin: "संदर्भ सीमा के भीतर",
      cardBelow: "सीमा से कम",
      cardAbove: "सीमा से अधिक",
      cardUnknown: "तुलना संभव नहीं",
      overviewTitle: "सारांश",
      breakdownTitle: "जांच-वार विवरण",
      breakdownHint:
        "सरल व्याख्या और डॉक्टर से पूछने वाले प्रश्न देखने के लिए किसी भी पंक्ति पर क्लिक करें।",
      sortLabel: "सीमा से बाहर के परिणाम पहले दिखाएं",
      thTest: "जांच",
      thResult: "परिणाम",
      thUnitCol: "इकाई",
      thRange: "मुद्रित संदर्भ सीमा",
      thVisual: "सीमा संकेतक",
      thStatus: "तुलना स्थिति",
      thDetails: "विवरण",
      relationshipsTitle: "ये जांच आपस में कैसे जुड़ी हैं",
      relationshipsHint:
        "इस रिपोर्ट में संबंधित मापों को एक साथ कैसे देखा जाता है, इसकी शैक्षिक जानकारी (यह निदान नहीं है)।",
      questionsTitle: "डॉक्टर से पूछने के लिए प्रश्न",
      questionsHint: "अपनी डॉक्टर अपॉइंटमेंट की तैयारी के लिए तटस्थ चर्चा प्रश्न।",
      copySummaryBtn: "डॉक्टर सारांश कॉपी करें",
      disclaimerTitle: "चिकित्सा अस्वीकरण:",
      disclaimer:
        "ReportSaathi AI एक शैक्षिक प्रदर्शन है और यह चिकित्सा निदान, प्रिस्क्रिप्शन, उपचार सलाह या नैदानिक निर्णय प्रदान नहीं करता है। कृपया अपने परिणामों पर योग्य चिकित्सक से चर्चा करें।",
      deletionTitle: "डेटा प्रबंधन सूचना:",
      deletionNote:
        "\"मेरा डेटा हटाएं\" पर क्लिक करने से इस एप्लिकेशन और आपके ब्राउज़र में मौजूद सभी फ़ाइलें, मान और परिणाम हट जाते हैं। यदि कोई दस्तावेज़ Google के Gemini API को भेजा गया था, तो स्थानीय डेटा हटाने से Google को भेजी जा चुकी जानकारी का हटना सुनिश्चित नहीं किया जा सकता।",
      explainBtn: "व्याख्या देखें",
      hideBtn: "छिपाएं",
      whatMeasures: "यह जांच क्या मापती है?",
      whatStatusMeans: "तुलना स्थिति का क्या अर्थ है?",
      whatAskDoctor: "मैं अपने डॉक्टर से क्या पूछ सकता/सकती हूँ?",
      visualUnavailable: "दृश्य बार उपलब्ध नहीं",
      matchedPrefix: "मिलान: ",
      reasonPrefix: "कारण: ",
      sourcePrefix: "स्रोत: ",
      selectedPrefix: "चयनित: ",
      removeRowLabel: "पंक्ति हटाएं",
      errUnsupportedFile: "असमर्थित फ़ाइल प्रकार। कृपया PDF, PNG, या JPEG फ़ाइल चुनें।",
      errFileTooLarge: "फ़ाइल बहुत बड़ी है। अधिकतम अनुमत आकार 4 MB है।",
      errExtractionFailed: "रिपोर्ट निकालने में समस्या हुई। आप इसके बजाय स्वयं मान दर्ज कर सकते हैं।",
      errNoTestsDetected: "इस दस्तावेज़ में कोई लैब जांच नहीं मिली। आप पंक्तियाँ स्वयं जोड़ सकते हैं।",
      errNetworkExtract: "दस्तावेज़ निकालते समय नेटवर्क त्रुटि। आप मैनुअल प्रविष्टि का उपयोग कर सकते हैं।",
      errSampleLoad: "नमूना रिपोर्ट लोड नहीं हो सकी।",
      errAnalyzeFailed: "विश्लेषण विफल रहा। कृपया अपनी प्रविष्टियाँ जांचें।",
      errNetworkAnalyze: "परिणामों का विश्लेषण करते समय नेटवर्क त्रुटि।",
      errNoGeminiKey:
        "इस सर्वर पर Gemini API कुंजी कॉन्फ़िगर नहीं है। PDF/चित्र निकालने के लिए .env में GEMINI_API_KEY जोड़ें, या काल्पनिक नमूना/मैनुअल प्रविष्टि का उपयोग करें।",
      clearedMsg: "इस एप्लिकेशन और ब्राउज़र में मौजूद सभी रिपोर्ट डेटा हटा दिया गया है।",
      copiedMsg: "डॉक्टर सारांश क्लिपबोर्ड पर कॉपी हो गया।",
      copyFallbackMsg: "सारांश कॉपी के लिए तैयार है।",
      summaryTitle: "ReportSaathi AI — डॉक्टर परामर्श सारांश",
      summaryOutOfRange: "संदर्भ सीमा से बाहर के माप:",
      summaryUnknown: "जिन मापों की तुलना नहीं हो सकी:",
      summaryQuestions: "डॉक्टर से चर्चा करने के लिए प्रश्न:",
      summaryNone: "- कोई नहीं",
      summaryPrintedRange: "मुद्रित सीमा: ",
      stageValidating: "चयनित फ़ाइल की जांच की जा रही है...",
      stageReading: "Gemini से रिपोर्ट पढ़ी जा रही है (इसमें कुछ सेकंड लग सकते हैं)। कृपया यह पेज खुला रखें।",
      stagePreparing: "सत्यापन के लिए निकाली गई जानकारी तैयार की जा रही है...",
      stageAnalyzing: "संदर्भ सीमाओं की तुलना और व्याख्या तैयार की जा रही है...",
      statusLabels: {
        "Within range": "संदर्भ सीमा के भीतर",
        "Below range": "सीमा से कम",
        "Above range": "सीमा से अधिक",
        "Couldn't compare": "तुलना संभव नहीं",
      },
      statusMeanings: {
        "Within range": "यह मान रिपोर्ट में मुद्रित संदर्भ सीमा के भीतर है।",
        "Below range": "यह मान रिपोर्ट में मुद्रित संदर्भ सीमा से कम है। डॉक्टर आपको इसका अर्थ समझा सकते हैं।",
        "Above range": "यह मान रिपोर्ट में मुद्रित संदर्भ सीमा से अधिक है। डॉक्टर आपको इसका अर्थ समझा सकते हैं।",
        "Couldn't compare": "दी गई जानकारी के आधार पर स्वचालित तुलना नहीं हो सकी।",
      },
      hiUnavailable: "इस भाषा में व्याख्या उपलब्ध नहीं है। (Explanation unavailable in Hindi.)",
      enUnavailable: "Explanation unavailable.",
      aiGeneratedBadge: "AI-जनित शैक्षिक सारांश (चिकित्सक द्वारा समीक्षित नहीं)",
    },
  };

  const state = {
    lang: "en",
    currentScreen: 1,
    selectedFile: null,
    objectUrl: null,
    sampleTitle: null,
    rows: [],
    lastResults: null,
    requestToken: 0,
    abortController: null,
    isExtracting: false,
    isAnalyzing: false,
  };

  const dropZone = document.getElementById("drop-zone");
  const fileInput = document.getElementById("file-input");
  const browseBtn = document.getElementById("browse-btn");
  const selectedFileLabel = document.getElementById("selected-file-label");
  const consentCheckbox = document.getElementById("gemini-consent");
  const extractBtn = document.getElementById("extract-btn");
  const manualBtn = document.getElementById("manual-btn");
  const uploadLoading = document.getElementById("upload-loading");
  const loadingText = document.getElementById("loading-text");

  const backToUploadBtn = document.getElementById("back-to-upload-btn");
  const previewContainer = document.getElementById("preview-container");
  const openPreviewLink = document.getElementById("open-preview-link");
  const verifyWarning = document.getElementById("verify-warning");
  const verifyTbody = document.getElementById("verify-tbody");
  const addRowBtn = document.getElementById("add-row-btn");
  const verifyCheckbox = document.getElementById("verify-checkbox");
  const analyzeBtn = document.getElementById("analyze-btn");

  const editValuesBtn = document.getElementById("edit-values-btn");
  const printBtn = document.getElementById("print-btn");
  const deleteDataBtn = document.getElementById("delete-data-btn");
  const sortOutOfRange = document.getElementById("sort-out-of-range");
  const resultsTbody = document.getElementById("results-tbody");
  const relationshipsCard = document.getElementById("relationships-card");
  const relationshipsList = document.getElementById("relationships-list");
  const doctorQuestionsList = document.getElementById("doctor-questions-list");
  const copySummaryBtn = document.getElementById("copy-summary-btn");
  const copyStatus = document.getElementById("copy-status");
  const langEnBtn = document.getElementById("lang-en-btn");
  const langHiBtn = document.getElementById("lang-hi-btn");

  function t(key) {
    return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
  }

  function applyLanguage() {
    document.documentElement.lang = state.lang;
    langEnBtn.classList.toggle("active", state.lang === "en");
    langHiBtn.classList.toggle("active", state.lang === "hi");
    langEnBtn.setAttribute("aria-pressed", state.lang === "en" ? "true" : "false");
    langHiBtn.setAttribute("aria-pressed", state.lang === "hi" ? "true" : "false");

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.getAttribute("data-i18n");
      if (k && I18N[state.lang][k]) {
        el.textContent = I18N[state.lang][k];
      }
    });

    if (state.selectedFile) {
      selectedFileLabel.textContent =
        t("selectedPrefix") + state.selectedFile.name + " (" + (state.selectedFile.size / 1024).toFixed(1) + " KB)";
    }

    if (!state.selectedFile && !state.sampleTitle) {
      clearPreview();
    }

    if (state.rows.length > 0 && state.currentScreen === 2) {
      renderVerifyTable();
    }

    if (state.lastResults) {
      renderResults(state.lastResults);
    }
  }

  function showScreen(stepNumber) {
    state.currentScreen = stepNumber;
    document.querySelectorAll(".screen").forEach((el) => el.classList.remove("active"));
    const map = { 1: "screen-upload", 2: "screen-verify", 3: "screen-results" };
    const target = document.getElementById(map[stepNumber]);
    if (target) target.classList.add("active");

    document.querySelectorAll(".stepper .step").forEach((stepEl) => {
      const s = Number(stepEl.dataset.step);
      stepEl.classList.remove("active", "completed");
      if (s === stepNumber) stepEl.classList.add("active");
      else if (s < stepNumber) stepEl.classList.add("completed");
    });
  }

  function showAlert(message, type) {
    const el = document.getElementById("global-alert");
    if (!message) {
      el.className = "alert hidden";
      el.textContent = "";
      return;
    }
    el.className = "alert " + (type || "info");
    el.textContent = message;
    el.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  function setLoadingStage(show, text) {
    if (show) {
      loadingText.textContent = text || t("stageReading");
      uploadLoading.classList.remove("hidden");
    } else {
      uploadLoading.classList.add("hidden");
    }
  }

  function updateExtractButton() {
    extractBtn.disabled = state.isExtracting || !(state.selectedFile && consentCheckbox.checked);
  }

  function revokePreviewUrl() {
    if (state.objectUrl) {
      URL.revokeObjectURL(state.objectUrl);
      state.objectUrl = null;
    }
  }

  function clearPreview() {
    revokePreviewUrl();
    previewContainer.textContent = "";
    const p = document.createElement("p");
    p.className = "muted-text";
    p.textContent = t("manualPreviewText");
    previewContainer.appendChild(p);
    openPreviewLink.classList.add("hidden");
    openPreviewLink.removeAttribute("href");
  }

  function renderPreview(file) {
    clearPreview();
    if (!file) return;

    const url = URL.createObjectURL(file);
    state.objectUrl = url;
    previewContainer.textContent = "";

    openPreviewLink.href = url;
    openPreviewLink.classList.remove("hidden");

    if (file.type === "application/pdf" || /\.pdf$/i.test(file.name)) {
      const iframe = document.createElement("iframe");
      iframe.src = url;
      iframe.title = "Uploaded PDF report preview";
      previewContainer.appendChild(iframe);
    } else {
      const img = document.createElement("img");
      img.src = url;
      img.alt = "Uploaded report preview";
      previewContainer.appendChild(img);
    }
  }

  function handleFileSelection(file) {
    showAlert("");
    if (!file) return;

    const typeOk = ALLOWED_TYPES.has(file.type) || ALLOWED_EXT_RE.test(file.name);
    if (!typeOk) {
      showAlert(t("errUnsupportedFile"), "error");
      return;
    }
    if (file.size > MAX_BYTES) {
      showAlert(t("errFileTooLarge"), "error");
      return;
    }

    state.selectedFile = file;
    state.sampleTitle = null;
    selectedFileLabel.textContent =
      t("selectedPrefix") + file.name + " (" + (file.size / 1024).toFixed(1) + " KB)";
    selectedFileLabel.classList.remove("hidden");
    updateExtractButton();
  }

  function resetVerification() {
    verifyCheckbox.checked = false;
    analyzeBtn.disabled = true;
  }

  function updateAnalyzeButton() {
    analyzeBtn.disabled = state.isAnalyzing || !(verifyCheckbox.checked && state.rows.length > 0);
  }

  function rowNeedsHighlight(row) {
    return Boolean(row.review_required) || !row.name || !row.value || !row.reference_range;
  }

  function renderVerifyTable() {
    verifyTbody.textContent = "";
    let anyWarning = false;

    state.rows.forEach((row, idx) => {
      const tr = document.createElement("tr");
      if (rowNeedsHighlight(row)) anyWarning = true;

      const fields = [
        { key: "name", placeholder: "e.g., Hemoglobin", required: true },
        { key: "value", placeholder: "e.g., 10.5", required: true },
        { key: "unit", placeholder: "e.g., g/dL", required: false },
        { key: "reference_range", placeholder: "e.g., 12.0-15.5", required: true },
      ];

      fields.forEach((f) => {
        const td = document.createElement("td");
        const input = document.createElement("input");
        input.type = "text";
        input.className = "edit-input";
        input.placeholder = f.placeholder;
        input.setAttribute("aria-label", f.placeholder.replace("e.g., ", "") + " #" + (idx + 1));
        input.value = row[f.key] || "";

        if ((row.review_required && !row[f.key]) || (f.required && !row[f.key])) {
          input.classList.add("needs-review");
        } else if (row.review_required && f.key === "name") {
          input.classList.add("needs-review");
        }

        input.addEventListener("input", () => {
          state.rows[idx][f.key] = input.value;
          state.rows[idx].review_required = false;
          input.classList.remove("needs-review");
          resetVerification();
        });

        td.appendChild(input);
        tr.appendChild(td);
      });

      const actionTd = document.createElement("td");
      const delBtn = document.createElement("button");
      delBtn.type = "button";
      delBtn.className = "remove-row-btn";
      delBtn.title = t("removeRowLabel");
      delBtn.setAttribute("aria-label", t("removeRowLabel"));
      delBtn.textContent = "\u00d7";
      delBtn.addEventListener("click", () => {
        state.rows.splice(idx, 1);
        resetVerification();
        renderVerifyTable();
      });
      actionTd.appendChild(delBtn);
      tr.appendChild(actionTd);

      verifyTbody.appendChild(tr);
    });

    verifyWarning.classList.toggle("hidden", !anyWarning);
    updateAnalyzeButton();
  }

  function statusClass(status) {
    if (status === "Within range") return "status-within";
    if (status === "Below range") return "status-below";
    if (status === "Above range") return "status-above";
    return "status-unknown";
  }

  function statusIcon(status) {
    if (status === "Within range") return "\u2713 ";
    if (status === "Below range") return "\u2193 ";
    if (status === "Above range") return "\u2191 ";
    return "? ";
  }

  function markerClass(status) {
    if (status === "Below range") return "marker-below";
    if (status === "Above range") return "marker-above";
    return "marker-within";
  }

  function buildRangeVisualCell(test) {
    const td = document.createElement("td");
    const rv = test.range_visual;
    if (!rv || !rv.eligible) {
      const span = document.createElement("span");
      span.className = "range-na";
      span.textContent = t("visualUnavailable");
      td.appendChild(span);
      return td;
    }

    const wrap = document.createElement("div");
    wrap.className = "range-visual-wrap";
    wrap.setAttribute(
      "aria-label",
      test.value + (test.unit ? " " + test.unit : "") + " (" + rv.low + " - " + rv.high + ")"
    );

    const track = document.createElement("div");
    track.className = "range-track";

    const interval = document.createElement("div");
    interval.className = "range-interval";
    interval.style.left = rv.range_start_pct + "%";
    interval.style.width = (rv.range_end_pct - rv.range_start_pct) + "%";

    const marker = document.createElement("div");
    marker.className = "range-marker " + markerClass(test.status);
    marker.style.left = rv.marker_pct + "%";

    track.appendChild(interval);
    track.appendChild(marker);

    const bounds = document.createElement("div");
    bounds.className = "range-bounds";
    const lowSpan = document.createElement("span");
    lowSpan.className = "range-bound-low";
    lowSpan.textContent = String(rv.low);
    const highSpan = document.createElement("span");
    highSpan.className = "range-bound-high";
    highSpan.textContent = String(rv.high);
    bounds.appendChild(lowSpan);
    bounds.appendChild(highSpan);

    wrap.appendChild(track);
    wrap.appendChild(bounds);
    td.appendChild(wrap);
    return td;
  }

  function getSortedTests(tests) {
    if (!sortOutOfRange || !sortOutOfRange.checked) {
      return tests;
    }
    const priority = { "Below range": 0, "Above range": 0, "Couldn't compare": 1, "Within range": 2 };
    return tests.slice().sort((a, b) => (priority[a.status] ?? 3) - (priority[b.status] ?? 3));
  }

  function renderResults(data) {
    state.lastResults = data;
    document.getElementById("count-within").textContent = String(data.counts.within);
    document.getElementById("count-below").textContent = String(data.counts.below);
    document.getElementById("count-above").textContent = String(data.counts.above);
    document.getElementById("count-unknown").textContent = String(data.counts.unknown);
    document.getElementById("factual-summary").textContent =
      state.lang === "hi" && data.summary_hi ? data.summary_hi : data.summary;

    resultsTbody.textContent = "";
    const statusMap = I18N[state.lang].statusLabels;
    const meaningMap = I18N[state.lang].statusMeanings;

    getSortedTests(data.tests || []).forEach((test) => {
      const tr = document.createElement("tr");
      tr.className = "result-row";
      tr.tabIndex = 0;

      const tdName = document.createElement("td");
      const strongName = document.createElement("strong");
      strongName.textContent = test.original_name;
      tdName.appendChild(strongName);
      if (test.canonical_name && test.canonical_name.toLowerCase() !== test.original_name.toLowerCase()) {
        const sub = document.createElement("div");
        sub.className = "muted-text";
        sub.style.fontSize = "12px";
        sub.textContent = t("matchedPrefix") + test.canonical_name;
        tdName.appendChild(sub);
      }
      tr.appendChild(tdName);

      const tdVal = document.createElement("td");
      tdVal.textContent = test.value;
      tr.appendChild(tdVal);

      const tdUnit = document.createElement("td");
      tdUnit.textContent = test.unit || "-";
      tr.appendChild(tdUnit);

      const tdRange = document.createElement("td");
      tdRange.textContent = test.reference_range;
      tr.appendChild(tdRange);

      tr.appendChild(buildRangeVisualCell(test));

      const tdStatus = document.createElement("td");
      const pill = document.createElement("span");
      pill.className = "status-pill " + statusClass(test.status);
      const iconSpan = document.createElement("span");
      iconSpan.setAttribute("aria-hidden", "true");
      iconSpan.textContent = statusIcon(test.status);
      pill.appendChild(iconSpan);
      pill.appendChild(document.createTextNode(statusMap[test.status] || test.status));
      tdStatus.appendChild(pill);
      tr.appendChild(tdStatus);

      const tdToggle = document.createElement("td");
      const toggleBtn = document.createElement("button");
      toggleBtn.type = "button";
      toggleBtn.className = "btn btn-small btn-outline";
      toggleBtn.setAttribute("aria-expanded", "false");
      toggleBtn.textContent = t("explainBtn");
      tdToggle.appendChild(toggleBtn);
      tr.appendChild(tdToggle);

      const detailTr = document.createElement("tr");
      detailTr.className = "detail-row hidden";
      const detailTd = document.createElement("td");
      detailTd.colSpan = 7;

      const grid = document.createElement("div");
      grid.className = "detail-grid";

      const b1 = document.createElement("div");
      b1.className = "detail-block";
      const h1 = document.createElement("h4");
      h1.textContent = t("whatMeasures");
      const p1 = document.createElement("p");
      if (state.lang === "hi") {
        p1.textContent = test.explanation_hi || t("hiUnavailable");
      } else {
        p1.textContent = test.explanation || t("enUnavailable");
      }
      b1.appendChild(h1);
      b1.appendChild(p1);
      if (test.source_url && test.source_name) {
        const link = document.createElement("a");
        link.href = test.source_url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        link.className = "preview-link";
        link.style.display = "inline-block";
        link.style.marginTop = "6px";
        link.textContent = t("sourcePrefix") + test.source_name;
        b1.appendChild(link);
      } else if (test.ai_generated_explanation && state.lang === "en") {
        const badge = document.createElement("span");
        badge.className = "ai-badge";
        badge.textContent = t("aiGeneratedBadge");
        b1.appendChild(badge);
      }
      grid.appendChild(b1);

      const b2 = document.createElement("div");
      b2.className = "detail-block";
      const h2 = document.createElement("h4");
      h2.textContent = t("whatStatusMeans");
      const p2 = document.createElement("p");
      p2.textContent =
        state.lang === "hi"
          ? meaningMap[test.status] || test.status_meaning
          : test.status_meaning;
      b2.appendChild(h2);
      b2.appendChild(p2);
      if (test.status === "Couldn't compare" && test.reason) {
        const pReason = document.createElement("p");
        pReason.className = "muted-text";
        pReason.style.marginTop = "4px";
        const rText = state.lang === "hi" && test.reason_hi ? test.reason_hi : test.reason;
        pReason.textContent = t("reasonPrefix") + rText;
        b2.appendChild(pReason);
      }
      grid.appendChild(b2);

      const b3 = document.createElement("div");
      b3.className = "detail-block";
      const h3 = document.createElement("h4");
      h3.textContent = t("whatAskDoctor");
      const ul = document.createElement("ul");
      const qList = state.lang === "hi" && test.questions_hi ? test.questions_hi : test.questions || [];
      qList.forEach((q) => {
        const li = document.createElement("li");
        li.textContent = q;
        ul.appendChild(li);
      });
      b3.appendChild(h3);
      b3.appendChild(ul);
      grid.appendChild(b3);

      detailTd.appendChild(grid);
      detailTr.appendChild(detailTd);

      const toggleDetails = () => {
        const isHidden = detailTr.classList.contains("hidden");
        detailTr.classList.toggle("hidden", !isHidden);
        toggleBtn.setAttribute("aria-expanded", isHidden ? "true" : "false");
        toggleBtn.textContent = isHidden ? t("hideBtn") : t("explainBtn");
      };

      tr.addEventListener("click", toggleDetails);
      tr.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          toggleDetails();
        }
      });

      resultsTbody.appendChild(tr);
      resultsTbody.appendChild(detailTr);
    });

    const rels = data.relationships || [];
    relationshipsList.textContent = "";
    if (rels.length > 0) {
      relationshipsCard.classList.remove("hidden");
      rels.forEach((rel) => {
        const card = document.createElement("div");
        card.className = "relationship-item";
        const h4 = document.createElement("h4");
        h4.textContent = (state.lang === "hi" ? rel.title_hi : rel.title) + " (" + rel.matched_tests.join(", ") + ")";
        const pDesc = document.createElement("p");
        pDesc.textContent = state.lang === "hi" ? rel.description_hi : rel.description;
        const pQ = document.createElement("p");
        pQ.className = "relationship-q";
        pQ.textContent = state.lang === "hi" ? rel.question_hi : rel.question;
        card.appendChild(h4);
        card.appendChild(pDesc);
        card.appendChild(pQ);
        relationshipsList.appendChild(card);
      });
    } else {
      relationshipsCard.classList.add("hidden");
    }

    doctorQuestionsList.textContent = "";
    const dqList =
      state.lang === "hi" && data.doctor_questions_hi
        ? data.doctor_questions_hi
        : data.doctor_questions || [];
    dqList.forEach((q) => {
      const li = document.createElement("li");
      li.textContent = q;
      doctorQuestionsList.appendChild(li);
    });
  }

  function buildDoctorSummaryText() {
    if (!state.lastResults) return "";
    const tests = state.lastResults.tests || [];
    const statusMap = I18N[state.lang].statusLabels;
    const outOfRange = tests.filter((x) => x.status === "Below range" || x.status === "Above range");
    const unknown = tests.filter((x) => x.status === "Couldn't compare");
    const dqList =
      state.lang === "hi" && state.lastResults.doctor_questions_hi
        ? state.lastResults.doctor_questions_hi
        : state.lastResults.doctor_questions || [];

    const lines = [t("summaryTitle"), ""];
    lines.push(t("summaryOutOfRange"));
    if (outOfRange.length === 0) {
      lines.push(t("summaryNone"));
    } else {
      outOfRange.forEach((x) => {
        lines.push(
          "- " + x.original_name + ": " + x.value + (x.unit ? " " + x.unit : "") +
          " (" + t("summaryPrintedRange") + x.reference_range + ") [" + (statusMap[x.status] || x.status) + "]"
        );
      });
    }
    lines.push("");
    lines.push(t("summaryUnknown"));
    if (unknown.length === 0) {
      lines.push(t("summaryNone"));
    } else {
      unknown.forEach((x) => {
        lines.push(
          "- " + x.original_name + ": " + x.value + (x.unit ? " " + x.unit : "") +
          " (" + t("summaryPrintedRange") + x.reference_range + ")"
        );
      });
    }
    lines.push("");
    lines.push(t("summaryQuestions"));
    dqList.slice(0, 3).forEach((q) => lines.push("- " + q));
    lines.push("");
    lines.push(t("disclaimer"));
    return lines.join("\n");
  }

  async function copyDoctorSummary() {
    const text = buildDoctorSummaryText();
    if (!text) return;
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(text);
        copyStatus.textContent = t("copiedMsg");
        copyStatus.classList.remove("hidden");
        return;
      }
    } catch (_err) {
      // Fallback below
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      copyStatus.textContent = t("copiedMsg");
    } catch (_e) {
      copyStatus.textContent = t("copyFallbackMsg");
    }
    document.body.removeChild(ta);
    copyStatus.classList.remove("hidden");
  }

  function deleteAllData() {
    state.requestToken += 1;
    if (state.abortController) {
      state.abortController.abort();
      state.abortController = null;
    }

    state.selectedFile = null;
    state.sampleTitle = null;
    state.rows = [];
    state.lastResults = null;
    state.isExtracting = false;
    state.isAnalyzing = false;
    extractBtn.removeAttribute("aria-busy");
    analyzeBtn.removeAttribute("aria-busy");
    fileInput.value = "";
    selectedFileLabel.textContent = "";
    selectedFileLabel.classList.add("hidden");
    consentCheckbox.checked = false;
    updateExtractButton();
    setLoadingStage(false);

    clearPreview();
    verifyTbody.textContent = "";
    resetVerification();

    resultsTbody.textContent = "";
    relationshipsList.textContent = "";
    relationshipsCard.classList.add("hidden");
    doctorQuestionsList.textContent = "";
    copyStatus.textContent = "";
    copyStatus.classList.add("hidden");
    if (sortOutOfRange) sortOutOfRange.checked = false;
    document.getElementById("factual-summary").textContent = "";
    ["count-within", "count-below", "count-above", "count-unknown"].forEach((id) => {
      document.getElementById(id).textContent = "0";
    });

    showScreen(1);
    showAlert(t("clearedMsg"), "info");
  }

  // Event Listeners
  langEnBtn.addEventListener("click", () => {
    state.lang = "en";
    applyLanguage();
  });
  langHiBtn.addEventListener("click", () => {
    state.lang = "hi";
    applyLanguage();
  });

  browseBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    fileInput.click();
  });

  dropZone.addEventListener("click", () => fileInput.click());
  dropZone.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      fileInput.click();
    }
  });

  dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("drag-over");
  });
  dropZone.addEventListener("dragleave", () => dropZone.classList.remove("drag-over"));
  dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("drag-over");
    if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileSelection(e.dataTransfer.files[0]);
    }
  });

  fileInput.addEventListener("change", () => {
    if (fileInput.files && fileInput.files[0]) {
      handleFileSelection(fileInput.files[0]);
    }
  });

  consentCheckbox.addEventListener("change", updateExtractButton);

  extractBtn.addEventListener("click", async () => {
    if (state.isExtracting || !state.selectedFile || !consentCheckbox.checked) return;
    state.isExtracting = true;
    showAlert("");
    setLoadingStage(true, t("stageValidating"));
    extractBtn.setAttribute("aria-busy", "true");
    extractBtn.disabled = true;

    const myToken = ++state.requestToken;
    if (state.abortController) state.abortController.abort();
    state.abortController = new AbortController();

    const formData = new FormData();
    formData.append("file", state.selectedFile);
    formData.append("consent", "true");

    try {
      setLoadingStage(true, t("stageReading"));
      const resp = await fetch("/api/extract", {
        method: "POST",
        body: formData,
        signal: state.abortController.signal,
      });
      setLoadingStage(true, t("stagePreparing"));
      const data = await resp.json().catch(() => ({}));
      if (myToken !== state.requestToken) return;

      if (!resp.ok) {
        showAlert(data.error || t("errExtractionFailed"), "error");
        return;
      }

      state.rows = (data.tests || []).map((tItem) => ({
        name: tItem.name || "",
        value: tItem.value || "",
        unit: tItem.unit || "",
        reference_range: tItem.reference_range || "",
        review_required: Boolean(tItem.review_required),
      }));

      if (state.rows.length === 0) {
        state.rows = [{ name: "", value: "", unit: "", reference_range: "", review_required: true }];
        showAlert(t("errNoTestsDetected"), "info");
      }

      renderPreview(state.selectedFile);
      resetVerification();
      renderVerifyTable();
      showScreen(2);
    } catch (err) {
      if (err && err.name === "AbortError") return;
      if (myToken !== state.requestToken) return;
      showAlert(t("errNetworkExtract"), "error");
    } finally {
      state.isExtracting = false;
      extractBtn.removeAttribute("aria-busy");
      if (myToken === state.requestToken) {
        setLoadingStage(false);
        updateExtractButton();
      }
    }
  });

  document.querySelectorAll(".sample-preset-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const sampleId = btn.getAttribute("data-sample") || "cbc";
      showAlert("");
      const myToken = ++state.requestToken;
      try {
        const resp = await fetch("/api/sample?id=" + encodeURIComponent(sampleId));
        const data = await resp.json();
        if (myToken !== state.requestToken) return;

        if (!resp.ok) {
          showAlert(data.error || t("errSampleLoad"), "error");
          return;
        }

        clearPreview();
        state.sampleTitle = data.title || "Fictional Sample Report";
        previewContainer.textContent = "";
        const p = document.createElement("p");
        p.className = "muted-text";
        p.textContent = state.sampleTitle;
        previewContainer.appendChild(p);

        state.rows = (data.tests || []).map((tItem) => ({
          name: tItem.name || "",
          value: tItem.value || "",
          unit: tItem.unit || "",
          reference_range: tItem.reference_range || "",
          review_required: Boolean(tItem.review_required),
        }));
        resetVerification();
        renderVerifyTable();
        showScreen(2);
      } catch (_err) {
        showAlert(t("errSampleLoad"), "error");
      }
    });
  });

  manualBtn.addEventListener("click", () => {
    showAlert("");
    state.sampleTitle = null;
    clearPreview();
    state.rows = [{ name: "", value: "", unit: "", reference_range: "", review_required: false }];
    resetVerification();
    renderVerifyTable();
    showScreen(2);
  });

  backToUploadBtn.addEventListener("click", () => {
    showAlert("");
    showScreen(1);
  });

  addRowBtn.addEventListener("click", () => {
    state.rows.push({ name: "", value: "", unit: "", reference_range: "", review_required: false });
    resetVerification();
    renderVerifyTable();
  });

  verifyCheckbox.addEventListener("change", updateAnalyzeButton);

  analyzeBtn.addEventListener("click", async () => {
    if (state.isAnalyzing || !verifyCheckbox.checked || state.rows.length === 0) return;
    state.isAnalyzing = true;
    showAlert("");
    analyzeBtn.setAttribute("aria-busy", "true");
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = t("stageAnalyzing");

    const myToken = ++state.requestToken;
    try {
      const resp = await fetch("/api/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ verified: true, tests: state.rows }),
      });
      const data = await resp.json().catch(() => ({}));
      if (myToken !== state.requestToken) return;

      if (!resp.ok) {
        showAlert(data.error || t("errAnalyzeFailed"), "error");
        updateAnalyzeButton();
        return;
      }

      renderResults(data);
      showScreen(3);
    } catch (_err) {
      if (myToken !== state.requestToken) return;
      showAlert(t("errNetworkAnalyze"), "error");
      updateAnalyzeButton();
    } finally {
      state.isAnalyzing = false;
      analyzeBtn.removeAttribute("aria-busy");
      analyzeBtn.textContent = t("analyzeBtn");
      updateAnalyzeButton();
    }
  });

  if (sortOutOfRange) {
    sortOutOfRange.addEventListener("change", () => {
      if (state.lastResults) renderResults(state.lastResults);
    });
  }

  if (copySummaryBtn) {
    copySummaryBtn.addEventListener("click", copyDoctorSummary);
  }

  editValuesBtn.addEventListener("click", () => {
    showAlert("");
    resetVerification();
    renderVerifyTable();
    showScreen(2);
  });

  printBtn.addEventListener("click", () => window.print());
  deleteDataBtn.addEventListener("click", deleteAllData);

  fetch("/health")
    .then((r) => (r.ok ? r.json() : null))
    .then((h) => {
      if (h && h.gemini_configured === false) {
        showAlert(t("errNoGeminiKey"), "info");
      }
    })
    .catch(() => {});
})();
