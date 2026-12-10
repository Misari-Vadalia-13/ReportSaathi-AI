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

  const state = {
    currentScreen: 1,
    selectedFile: null,
    objectUrl: null,
    rows: [],
    requestToken: 0,
    abortController: null,
    isExtracting: false,
    isAnalyzing: false,
  };

  // Elements
  const dropZone = document.getElementById("drop-zone");
  const fileInput = document.getElementById("file-input");
  const browseBtn = document.getElementById("browse-btn");
  const selectedFileLabel = document.getElementById("selected-file-label");
  const consentCheckbox = document.getElementById("gemini-consent");
  const extractBtn = document.getElementById("extract-btn");
  const sampleBtn = document.getElementById("sample-btn");
  const manualBtn = document.getElementById("manual-btn");
  const uploadLoading = document.getElementById("upload-loading");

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
  const resultsTbody = document.getElementById("results-tbody");
  const doctorQuestionsList = document.getElementById("doctor-questions-list");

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
    p.textContent = "No document uploaded (Manual Entry Mode).";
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
      showAlert("Unsupported file type. Please choose a PDF, PNG, or JPEG file.", "error");
      return;
    }
    if (file.size > MAX_BYTES) {
      showAlert("File is too large. Maximum allowed size is 4 MB.", "error");
      return;
    }

    state.selectedFile = file;
    selectedFileLabel.textContent = "Selected: " + file.name + " (" + (file.size / 1024).toFixed(1) + " KB)";
    selectedFileLabel.classList.remove("hidden");
    updateExtractButton();
  }

  function resetVerification() {
    verifyCheckbox.checked = false;
    analyzeBtn.disabled = true;
  }

  function updateAnalyzeButton() {
    analyzeBtn.disabled = !(verifyCheckbox.checked && state.rows.length > 0);
  }

  function rowNeedsHighlight(row) {
    return (
      Boolean(row.review_required) ||
      !row.name ||
      !row.value ||
      !row.reference_range
    );
  }

  function renderVerifyTable() {
    verifyTbody.textContent = "";
    let anyWarning = false;

    state.rows.forEach((row, idx) => {
      const tr = document.createElement("tr");
      const flagged = rowNeedsHighlight(row);
      if (flagged) anyWarning = true;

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
        input.setAttribute("aria-label", f.placeholder.replace("e.g., ", "") + " for row " + (idx + 1));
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
      delBtn.title = "Remove row";
      delBtn.setAttribute("aria-label", "Remove row");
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

  function renderResults(data) {
    document.getElementById("count-within").textContent = String(data.counts.within);
    document.getElementById("count-below").textContent = String(data.counts.below);
    document.getElementById("count-above").textContent = String(data.counts.above);
    document.getElementById("count-unknown").textContent = String(data.counts.unknown);
    document.getElementById("factual-summary").textContent = data.summary;

    resultsTbody.textContent = "";

    data.tests.forEach((test) => {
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
        sub.textContent = "Matched: " + test.canonical_name;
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

      const tdStatus = document.createElement("td");
      const pill = document.createElement("span");
      pill.className = "status-pill " + statusClass(test.status);
      const iconSpan = document.createElement("span");
      iconSpan.setAttribute("aria-hidden", "true");
      iconSpan.textContent = statusIcon(test.status);
      pill.appendChild(iconSpan);
      pill.appendChild(document.createTextNode(test.status));
      tdStatus.appendChild(pill);
      tr.appendChild(tdStatus);

      const tdToggle = document.createElement("td");
      const toggleBtn = document.createElement("button");
      toggleBtn.type = "button";
      toggleBtn.className = "btn btn-small btn-outline";
      toggleBtn.setAttribute("aria-expanded", "false");
      toggleBtn.textContent = "Explain";
      tdToggle.appendChild(toggleBtn);
      tr.appendChild(tdToggle);

      // Expandable detail row
      const detailTr = document.createElement("tr");
      detailTr.className = "detail-row hidden";
      const detailTd = document.createElement("td");
      detailTd.colSpan = 6;

      const grid = document.createElement("div");
      grid.className = "detail-grid";

      // Block 1: What does this test measure?
      const b1 = document.createElement("div");
      b1.className = "detail-block";
      const h1 = document.createElement("h4");
      h1.textContent = "What does this test measure?";
      const p1 = document.createElement("p");
      p1.textContent = test.explanation;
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
        link.textContent = "Source: " + test.source_name;
        b1.appendChild(link);
      } else if (test.ai_generated_explanation) {
        const badge = document.createElement("span");
        badge.className = "ai-badge";
        badge.textContent = "AI-generated educational summary (not professionally reviewed)";
        b1.appendChild(badge);
      }
      grid.appendChild(b1);

      // Block 2: What does the comparison status mean?
      const b2 = document.createElement("div");
      b2.className = "detail-block";
      const h2 = document.createElement("h4");
      h2.textContent = "What does the comparison status mean?";
      const p2 = document.createElement("p");
      p2.textContent = test.status_meaning;
      b2.appendChild(h2);
      b2.appendChild(p2);
      if (test.status === "Couldn't compare" && test.reason) {
        const pReason = document.createElement("p");
        pReason.className = "muted-text";
        pReason.style.marginTop = "4px";
        pReason.textContent = "Reason: " + test.reason;
        b2.appendChild(pReason);
      }
      grid.appendChild(b2);

      // Block 3: What can I ask my doctor?
      const b3 = document.createElement("div");
      b3.className = "detail-block";
      const h3 = document.createElement("h4");
      h3.textContent = "What can I ask my doctor?";
      const ul = document.createElement("ul");
      (test.questions || []).forEach((q) => {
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
        toggleBtn.textContent = isHidden ? "Hide" : "Explain";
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

    doctorQuestionsList.textContent = "";
    (data.doctor_questions || []).forEach((q) => {
      const li = document.createElement("li");
      li.textContent = q;
      doctorQuestionsList.appendChild(li);
    });
  }

  function deleteAllData() {
    // Invalidate any in-flight responses so late responses cannot restore deleted data
    state.requestToken += 1;
    if (state.abortController) {
      state.abortController.abort();
      state.abortController = null;
    }

    state.selectedFile = null;
    state.rows = [];
    state.isExtracting = false;
    state.isAnalyzing = false;
    extractBtn.removeAttribute("aria-busy");
    analyzeBtn.removeAttribute("aria-busy");
    fileInput.value = "";
    selectedFileLabel.textContent = "";
    selectedFileLabel.classList.add("hidden");
    consentCheckbox.checked = false;
    updateExtractButton();
    uploadLoading.classList.add("hidden");

    clearPreview();
    verifyTbody.textContent = "";
    resetVerification();

    resultsTbody.textContent = "";
    doctorQuestionsList.textContent = "";
    document.getElementById("factual-summary").textContent = "";
    ["count-within", "count-below", "count-above", "count-unknown"].forEach((id) => {
      document.getElementById(id).textContent = "0";
    });

    showScreen(1);
    showAlert(
      "All report data held in this application and browser has been cleared.",
      "info"
    );
  }

  // Event Listeners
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
    uploadLoading.classList.remove("hidden");
    extractBtn.setAttribute("aria-busy", "true");
    extractBtn.disabled = true;

    const myToken = ++state.requestToken;
    if (state.abortController) state.abortController.abort();
    state.abortController = new AbortController();

    const formData = new FormData();
    formData.append("file", state.selectedFile);
    formData.append("consent", "true");

    try {
      const resp = await fetch("/api/extract", {
        method: "POST",
        body: formData,
        signal: state.abortController.signal,
      });
      const data = await resp.json().catch(() => ({}));
      if (myToken !== state.requestToken) return;

      if (!resp.ok) {
        showAlert(data.error || "Extraction failed. You can enter values manually instead.", "error");
        return;
      }

      state.rows = (data.tests || []).map((t) => ({
        name: t.name || "",
        value: t.value || "",
        unit: t.unit || "",
        reference_range: t.reference_range || "",
        review_required: Boolean(t.review_required),
      }));

      if (state.rows.length === 0) {
        state.rows = [{ name: "", value: "", unit: "", reference_range: "", review_required: true }];
        showAlert("No laboratory tests were detected in this document. You can add rows manually.", "info");
      }

      renderPreview(state.selectedFile);
      resetVerification();
      renderVerifyTable();
      showScreen(2);
    } catch (err) {
      if (err && err.name === "AbortError") return;
      if (myToken !== state.requestToken) return;
      showAlert("Network error while extracting document. You can use manual entry instead.", "error");
    } finally {
      state.isExtracting = false;
      extractBtn.removeAttribute("aria-busy");
      if (myToken === state.requestToken) {
        uploadLoading.classList.add("hidden");
        updateExtractButton();
      }
    }
  });

  sampleBtn.addEventListener("click", async () => {
    showAlert("");
    const myToken = ++state.requestToken;
    try {
      const resp = await fetch("/api/sample?id=clean");
      const data = await resp.json();
      if (myToken !== state.requestToken) return;

      if (!resp.ok) {
        showAlert(data.error || "Could not load sample report.", "error");
        return;
      }

      clearPreview();
      previewContainer.textContent = "";
      const p = document.createElement("p");
      p.className = "muted-text";
      p.textContent = data.title || "Fictional Sample Report";
      previewContainer.appendChild(p);

      state.rows = (data.tests || []).map((t) => ({
        name: t.name || "",
        value: t.value || "",
        unit: t.unit || "",
        reference_range: t.reference_range || "",
        review_required: Boolean(t.review_required),
      }));
      resetVerification();
      renderVerifyTable();
      showScreen(2);
    } catch (_err) {
      showAlert("Failed to load sample report.", "error");
    }
  });

  manualBtn.addEventListener("click", () => {
    showAlert("");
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
        showAlert(data.error || "Analysis failed. Please check your entries.", "error");
        updateAnalyzeButton();
        return;
      }

      renderResults(data);
      showScreen(3);
    } catch (_err) {
      if (myToken !== state.requestToken) return;
      showAlert("Network error while analyzing results.", "error");
      updateAnalyzeButton();
    } finally {
      state.isAnalyzing = false;
      analyzeBtn.removeAttribute("aria-busy");
    }
  });

  editValuesBtn.addEventListener("click", () => {
    showAlert("");
    resetVerification();
    renderVerifyTable();
    showScreen(2);
  });

  printBtn.addEventListener("click", () => window.print());
  deleteDataBtn.addEventListener("click", deleteAllData);

  // Check if Gemini is configured so users get clear guidance before uploading
  fetch("/health")
    .then((r) => (r.ok ? r.json() : null))
    .then((h) => {
      if (h && h.gemini_configured === false) {
        showAlert(
          "Gemini API key is not configured on this server yet. Add GEMINI_API_KEY to .env for PDF/image extraction, or use 'Try fictional sample report' / 'Enter values manually'.",
          "info"
        );
      }
    })
    .catch(() => {});
})();
