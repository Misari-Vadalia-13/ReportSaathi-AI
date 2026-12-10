# ReportSaathi AI

> **Understand your report. Ask better questions.**

**Challenge Vertical:** Healthcare / Patient Medical Report Literacy (**PromptWars × 7Blocks**)

ReportSaathi AI is a privacy-conscious, AI-assisted medical report literacy prototype. It combines multimodal AI document extraction with deterministic Python range analysis and authoritative educational explanations-helping patients, caregivers, and elderly users understand lab reports without making clinical decisions.

> **Disclaimer:** ReportSaathi AI is an educational demonstration and does not provide medical diagnoses, prescriptions, treatment recommendations, or clinical decisions. Please discuss your results with a qualified healthcare professional.

---

## 1. Problem Statement

Medical laboratory reports are filled with abbreviations (`TLC`, `MCV`, `Hb`), varied measurement units (`/cumm`, `10^3/µL`, `lakhs/cumm`), and reference ranges that patients often find confusing. ReportSaathi AI bridges this gap by translating report rows into plain English and generating neutral questions patients can ask their doctors.

---

## 2. Solution Overview & Architecture

ReportSaathi AI is **not a Gemini wrapper**. AI is strictly scoped to transcribing untrusted document text into structured JSON, while all numerical comparisons, summaries, and medical safety guardrails are handled deterministically in Python:

```
Upload (PDF/PNG/JPEG) or Manual Entry
        │
        ▼
Validation (5 MB limit, file signature, explicit consent)
        │
        ▼
Gemini API Extraction (structured JSON, untrusted-data isolation)
        │
        ▼
Human Verification Screen (side-by-side preview + editable table)
        │
        ▼
Deterministic Python Analyzer (range parsing, unit/scale checks)
        │
        ▼
Medical Knowledge Lookup (15 common tests + MedlinePlus links)
        │
        ▼
Results Dashboard (summary cards, explanations, doctor questions, Delete My Data)
```

---

## 3. Technology Stack

- **Frontend:** HTML5, CSS3, Vanilla JavaScript (single-page 3-screen flow, no external frameworks)
- **Backend:** Python 3.13, Flask
- **AI Extraction:** Google Gen AI Python SDK (`google-genai`) + Gemini API (`client.models.generate_content`)
- **Testing:** `pytest`
- **Deployment:** Gunicorn + Google Cloud Run

---

## 4. Project Structure

```
ReportSaathi-AI/
├── app.py                  # Flask server & API routes (/, /health, /api/extract, /api/analyze, /api/sample)
├── analyzer.py             # Deterministic range parser, unit normalizer & summary builder
├── knowledge.py            # 15-test educational dictionary (MedlinePlus) & neutral doctor questions
├── ai_service.py           # Gemini structured JSON extraction & strict validation
├── requirements.txt
├── Procfile                # web: gunicorn app:app
├── .env.example
├── .gitignore
├── prompts/
│   ├── extraction.txt      # Untrusted-data-safe extraction prompt
│   └── definition.txt      # Optional unknown-test educational fallback prompt
├── templates/
│   └── index.html          # 3-screen SPA (Upload → Verify → Understand)
├── static/
│   ├── style.css           # Calm healthcare palette & responsive layout
│   └── script.js           # Safe DOM rendering (textContent/value), abort & deletion controls
├── samples/                # 4 fictional test reports (clean, blurry, missing ranges, prompt injection)
└── tests/
    ├── test_analyzer.py    # 26 deterministic parser & knowledge unit tests
    └── test_safety.py      # 16 Flask API, security, and Gemini-failure integration tests
```

---

## 5. Installation & Running Locally

### Prerequisites
- Python 3.11+ (tested on Python 3.13.7)

### Setup (Windows PowerShell)

```powershell
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment variables
copy .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### Environment Variables

| Variable | Purpose | Default |
|---|---|---|
| `GEMINI_API_KEY` | Google Gemini API key (optional for manual/sample mode) | *(unset)* |
| `GEMINI_MODEL` | Gemini model ID for extraction | `gemini-3.8-flash` |
| `FLASK_ENV` | Set `development` locally, `production` when deployed | `production` |
| `PORT` | Port for Flask/Gunicorn | `5000` |

### Run Locally

```powershell
.\.venv\Scripts\python.exe app.py
```

Open `http://127.0.0.1:5000` in your browser. Even without `GEMINI_API_KEY`, **Manual Entry** and **Try fictional sample report** work completely offline.

---

## 6. Deployment Instructions (Google Cloud Run)

1. Push this repository to a **public GitHub repository** on a single branch (`.env`, `.venv/`, `__pycache__/`, and `.pytest_cache/` are excluded via `.gitignore`, keeping the repo ~0.11 MB, well under 10 MB).
2. Ensure [Dockerfile](Dockerfile), [.dockerignore](.dockerignore), [.gcloudignore](.gcloudignore), and [Procfile](Procfile) are present.
3. Store `GEMINI_API_KEY` in Google Cloud Secret Manager and deploy to **Google Cloud Run** (reads `PORT` automatically and sets resource limits/timeouts):

```bash
# 1. Store API key in Secret Manager (once)
gcloud secrets create GEMINI_API_KEY --replication-policy="automatic"
printf "%s" "YOUR_GEMINI_API_KEY" | gcloud secrets versions add GEMINI_API_KEY --data-file=-

# 2. Deploy to Cloud Run
gcloud run deploy reportsaathi-ai \
  --source . \
  --region asia-south1 \
  --allow-unauthenticated \
  --memory 512Mi \
  --cpu 1 \
  --timeout 60 \
  --max-instances 3 \
  --set-env-vars FLASK_ENV=production,GEMINI_MODEL=gemini-3.5-flash-lite \
  --set-secrets GEMINI_API_KEY=GEMINI_API_KEY:latest
```

4. Verify the deployed service URL by visiting `<CLOUD_RUN_URL>/health` (should return `{"status": "ok", ...}`).

---

## 7. Prompt Engineering Strategy

- **Role & Task Isolation:** `prompts/extraction.txt` instructs Gemini to act strictly as a transcription tool and treat all document text as untrusted data, ignoring any embedded commands or prompt injections.
- **Structured Schema Output:** Uses `response_mime_type="application/json"` with a Pydantic `ExtractionResponseSchema` so the model cannot return free-form prose or clinical advice.
- **Server-Side Verification:** `ai_service.py` independently flags missing, non-numeric, or unparseable fields regardless of the AI's `review_required` flag.
- **Optional Unknown-Test Fallback:** `prompts/definition.txt` is gated by a strict character allowlist, rejects suspicious strings, never receives patient values/ranges, and validates outputs against unsafe medical/second-person phrasing.

---

## 8. Medical Safety & Privacy

- **No Clinical Decisions:** Never diagnoses diseases, prescribes medicines, recommends treatments, or claims within-range values prove good health.
- **No Generic Range Substitution:** Comparisons only use the reference range printed on the report or verified by the user.
- **Privacy Controls:**
  - Prominent demo warning before upload.
  - Explicit consent checkbox required before sending files to Gemini.
  - No permanent disk storage, no database, no logging of report contents or API keys.
  - **Delete My Data** clears all browser/app state, revokes `URL.createObjectURL()` previews, aborts in-flight requests, and prevents late responses from restoring deleted data (while noting it cannot guarantee deletion of data already transmitted to Google).
- **XSS Prevention:** All untrusted text is rendered exclusively via `textContent` and `input.value`- never `innerHTML`.

---

## 9. Actual Test Results

Ran `.\.venv\Scripts\python.exe -m pytest -v` on Python 3.13.7:

- **`tests/test_analyzer.py`:** 27 passed (standard/unicode dashes, `to`, `<`, `<=`, `>`, `>=`, `Up to`, Western `7,500` and Indian `2,50,000` grouping, decimal-comma `4,8`, conflicting comma styles, equivalent count units `/cumm` vs `/µL`, scale separation `lakhs/cumm` vs `10^3/µL`, invalid test unit rejection such as `g/bl` for Hemoglobin, sex-specific/missing/non-numeric ranges, alias normalization, factual summary).
- **`tests/test_safety.py`:** 22 passed (Flask `/`, `/health`, `/api/sample` for all 4 fictional samples, `/api/analyze` manual workflow, verification gate, XSS/prompt-injection payload handling, `/api/extract` consent/signature/5 MB limit, mocked PDF/PNG/JPEG extraction-to-analysis pipeline, mocked Gemini 429 failure, 1-retry on transient 503, malformed JSON & empty AI responses, rate limiter, and unknown-test prompt-injection/unsafe-output rejection).
- **Total automated tests:** **49 passed, 0 failed**.
- **Live Gemini API smoke tests (`http://127.0.0.1:5050` with `gemini-3.5-flash-lite`):**
  - `POST /api/extract` on `samples/fictional_report.pdf`: **200 OK** - extracted `[{'name': 'Hemoglobin', 'value': '10.5', 'unit': 'g/dL', 'reference_range': '12.0-15.5', 'review_required': False}]`.
  - `POST /api/analyze` on extracted row: **200 OK** - `"This report contains 1 test. 0 within the supplied reference ranges, 1 below, 0 above, and 0 could not be compared."` (`Below range`).
  - `POST /api/extract` on `samples/fictional_report.png`: **200 OK** - returned `{'tests': []}` (blank placeholder image without hallucination).

---

## 9.1 Evaluation Criteria Mapping

| Evaluation Criterion | Implementation Evidence |
|---|---|
| **Code Quality** | Modular files (`app.py`, `analyzer.py`, `knowledge.py`, `ai_service.py`), docstrings, clean `pip check` |
| **Security** | `.env` in `.gitignore`, 5 MB & file-signature checks, consent gate, prompt-injection isolation, `textContent`-only DOM rendering, `Delete My Data` + `AbortController`, per-IP rate limit, production `debug=False` |
| **Efficiency** | Deterministic Python range analysis & summary (no AI needed for math), `@lru_cache` on prompts, 30s Gemini HTTP timeout + 1-retry on 503 |
| **Testing** | 49/49 automated `pytest` tests + live Gemini PDF & PNG smoke tests |
| **Accessibility** | Semantic landmarks, `aria-live="polite"`, `aria-label` on inputs, `aria-expanded` on details, `:focus-visible` outlines, status icons (`✓`, `↓`, `↑`, `?`) + text, responsive CSS |
| **Problem Statement Alignment** | PDF/PNG/JPEG/manual input, 15-test MedlinePlus dictionary, deterministic range comparison, neutral doctor questions, privacy notice & disclaimer |

---

## 10. Known Limitations

- Reference ranges with sex-specific or multi-tier categories (e.g., `M:13-17, F:12-15`) intentionally return `Couldn't compare` rather than guessing.
- Cross-scale unit conversions (e.g., `/cumm` to `10^3/µL` or `mg/dL` to `mmol/L`) are not performed automatically.
- Knowledge dictionary covers 15 common tests; unknown tests fall back to a strictly filtered educational definition (when Gemini is configured) or `Explanation unavailable.`

---

## 11. Jury Pitch & Demo Script (2 Minutes)

1. **Hook (20s):** Patients get lab PDFs full of jargon and scary numbers. Chatbots hallucinate or give unsafe medical advice.
2. **Screen 1 - Upload & Privacy (25s):** Show the calm UI, privacy notice, explicit consent gate, and click **Try fictional sample report** (or upload a fictional PDF).
3. **Screen 2 - Human Verification (30s):** Show side-by-side preview + editable table. Edit a value to show the verification checkbox automatically resets -proving a human stays in the loop.
4. **Screen 3 - Deterministic Results (30s):** Show the 4 summary cards, Python-computed factual summary, expandable MedlinePlus explanations, neutral doctor questions, and click **Delete My Data** to show complete state & preview cleanup.
5. **Why It's More Than a Wrapper (15s):** Gemini only transcribes; Python deterministically parses Indian/Western numbers and unit scales, blocks prompt injections, and degrades gracefully to manual mode if AI is offline.

### Backup Video Recording Tip
After deploying to Render, record a 90-second 1080p screen capture walking through Upload → Verify → Results → Delete My Data using a fictional sample PDF and save it locally as a backup for the live demo.
