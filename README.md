<div align="center">

<img src="docs/banner.svg" alt="ReportSaathi AI - Understand your report. Ask better questions." width="100%" />

<h3>Understand your report. Ask better questions.</h3>

<p>
  A privacy-conscious, AI-assisted medical report literacy prototype combining multimodal Gemini extraction with deterministic Python range analysis.<br/>
  Built for patients, caregivers, and elderly users to understand lab reports without making clinical decisions.
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.13-0E7490?style=flat-square&logo=python&logoColor=white" alt="Python 3.13" />
  <img src="https://img.shields.io/badge/Flask-3.1-0B3C49?style=flat-square&logo=flask&logoColor=white" alt="Flask 3.1" />
  <img src="https://img.shields.io/badge/Gemini-3.5_Flash--Lite-0E7490?style=flat-square&logo=google&logoColor=white" alt="Gemini 3.5 Flash-Lite" />
  <img src="https://img.shields.io/badge/JavaScript-Vanilla-0B3C49?style=flat-square&logo=javascript&logoColor=white" alt="Vanilla JavaScript" />
  <img src="https://img.shields.io/badge/Vercel-Live_Deployment-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel Live Deployment" />
  <img src="https://img.shields.io/badge/Tests-89_Passed-14533B?style=flat-square" alt="89 Tests Passed" />
  <img src="https://img.shields.io/badge/Hackathon-PromptWars_%C3%97_7Blocks-1E407A?style=flat-square" alt="PromptWars x 7Blocks" />
</p>

<p>
  <a href="https://reportsaathi-ai.vercel.app"><strong>Live Demo (Vercel)</strong></a> &bull;
  <a href="https://github.com/Misari-Vadalia-13/ReportSaathi-AI">GitHub Repository</a> &bull;
  <a href="#3-application-screenshots">Screenshots</a> &bull;
  <a href="#4-system-architecture">Architecture</a> &bull;
  <a href="#10-installation-and-quick-start">Quick Start</a> &bull;
  <a href="#12-testing-and-quality-assurance">Test Report</a> &bull;
  <a href="#promptwars-evaluation-criteria--implementation--evidence">Evaluation Mapping</a>
</p>

</div>

> **Educational Demo Disclaimer:** ReportSaathi AI is an educational hackathon prototype for fictional reports only. It does **not** provide medical diagnoses, prescriptions, treatment recommendations, or clinical decisions. Always discuss real laboratory results with a qualified healthcare professional.

---

## 1. Problem & Solution

Laboratory reports are written for clinicians -packed with abbreviations (`TLC`, `MCV`, `Hb`), inconsistent units (`/cumm`, `10^3/µL`, `lakhs/cumm`), regional number formatting (`2,50,000` vs `7,500`), and printed reference ranges that patients struggle to interpret.

**ReportSaathi AI** solves this by separating **document transcription** (multimodal AI) from **numerical comparison and patient safety** (deterministic Python):

| Aspect | Unrestricted AI Chatbot | ReportSaathi AI (Hybrid Architecture) |
|---|---|---|
| **Numerical comparison** | Probabilistic text generation | Deterministic Python parser ([`analyzer.py`](analyzer.py)) |
| **Reference ranges** | May substitute generic web ranges | Uses **only** the verified range printed on the report |
| **Unit & scale safety** | May confuse `/cumm` vs `10^3/µL` | Enforces strict scale separation; returns `Couldn't compare` if mismatched |
| **Human oversight** | None before output | Mandatory side-by-side verification screen before analysis |
| **AI downtime / offline** | Completely unusable | Full manual-entry and sample-report workflow works offline |
| **Clinical boundaries** | Can drift into advice or diagnoses | Fixed neutral doctor-question templates; zero diagnosis generation |

---

## 2. Key Features

- **Multimodal PDF & Image Extraction:** Accepts PDF, PNG, and JPEG uploads (up to 4 MB to stay within Vercel's 4.5 MB serverless payload limit) with preliminary file-signature validation.
- **Structured Gemini JSON Output:** Uses `google-genai` `response_schema` to transcribe only printed test rows without prose.
- **Human-in-the-Loop Verification:** Displays the original document beside an editable table; editing any cell automatically resets verification.
- **Deterministic Reference Range Analysis:** Evaluates intervals (`70-100`, `70 to 100`), Unicode dashes, inequalities (`<200`, `<=200`, `>40`, `>=40`), and `Up to 5.0`.
- **Indian & Western Number Grouping:** Supports `2,50,000` (Indian), `7,500` (Western), and `4,8` (decimal-comma) while rejecting conflicting notations.
- **Medical Unit & Scale Validation:** Normalizes equivalent count units (`/cumm`, `/µL`, `cells/µL`) and standard SI equivalents (`10^9/L` = `10^3/µL`, `10^12/L` = `10^6/µL`) without cross-scale conversion, and rejects invalid test units (e.g., `g/bl` for Hemoglobin).
- **Plain-English Explanations:** Covers 35 common laboratory tests in [`knowledge.py`](knowledge.py) (with English & Hindi explanations and MedlinePlus links), using conservative punctuation normalization while keeping clinically distinct tests separate (e.g., `RDW-CV` vs `RDW-SD`, `Total Calcium` vs `Ionized Calcium`, `Free T4` vs `Total T4`).
- **Neutral Doctor Questions:** Fixed, non-diagnostic discussion prompts tailored to the report's computed summary counts.
- **Privacy & Deletion Controls:** Prominent demo warning, explicit consent checkbox, no persistent storage, and **Delete My Data** with `AbortController` + object-URL revocation.
- **Manual-Entry Fallback & Fictional Samples:** Works completely offline without Gemini via manual entry or 4 built-in fictional sample reports.
- **Responsive & Accessible UI:** Keyboard navigation, `:focus-visible` outlines, `aria-label` / `aria-expanded` / `aria-live` attributes, and status icons (`✓`, `↓`, `↑`, `?`) paired with text.

---

## 3. Application Screenshots

All screenshots below were captured from the live application running on `http://127.0.0.1:5050` using fictional report data.

| 1. Upload & Privacy Consent | 2. Side-by-Side Verification |
|---|---|
| <img src="docs/screenshots/01_upload.png" alt="ReportSaathi AI Upload screen showing drag-and-drop upload, privacy notice, consent checkbox, sample report button, and manual entry" width="100%" /> | <img src="docs/screenshots/02_verify.png" alt="ReportSaathi AI Verification screen with editable test table, add/remove row controls, and verification checkbox" width="100%" /> |

| 3. Results Summary Dashboard | 4. Expandable Explanations & Doctor Questions |
|---|---|
| <img src="docs/screenshots/03_results_dashboard.png" alt="ReportSaathi AI Results dashboard showing 4 summary cards, factual summary, and status icons" width="100%" /> | <img src="docs/screenshots/04_explanations_questions.png" alt="Expanded test explanation with MedlinePlus source link, comparison meaning, and neutral doctor questions" width="100%" /> |

<details>
<summary><strong>5. Mobile Responsive Interface (390×844 viewport)</strong></summary>
<br/>
<p align="center">
  <img src="docs/screenshots/05_mobile_responsive.png" alt="ReportSaathi AI responsive mobile view showing stacked summary cards and readable results" width="360" />
</p>
</details>

---

## 4. System Architecture

ReportSaathi AI is **more than a Gemini wrapper**: Gemini is restricted strictly to untrusted-document transcription, while all numerical comparisons, unit/scale checks, summaries, and medical safety guardrails execute deterministically in Python.

```mermaid
flowchart LR
    U([Patient / Caregiver]) --> Choice{Input Mode}
    Choice -->|PDF / PNG / JPEG + Consent| Val[Server Validation<br/>5 MB + Magic Bytes + Rate Limit]
    Choice -->|Manual Entry / Sample| Verify
    Val -->|Success| AI["Gemini API Extraction<br/>(Untrusted Data -> Structured JSON)"]
    Val -->|Invalid File| Err[Friendly Error + Manual Fallback]
    AI -->|API Failure / 429 / 503| Err
    Err --> Choice
    AI -->|Extracted Rows| Verify[Human Verification Screen<br/>Editable Table + Flagged Fields]
    Verify -->|Confirmed| Det["Deterministic Python Analyzer<br/>(Range Math + Unit/Scale Rules)"]
    Det --> KB["Medical Knowledge Engine<br/>(15 Tests + MedlinePlus + Neutral Questions)"]
    KB --> Dash[Results Dashboard<br/>Summary Cards + Print + Delete My Data]

    style AI fill:#EEF0FB,stroke:#0E7490,color:#0B3C49
    style Det fill:#E3F4EC,stroke:#14533B,color:#14533B
    style KB fill:#E3F4EC,stroke:#14533B,color:#14533B
```

---

## 5. Technical Innovation

- **Separation of Transcription from Decisions:** Gemini never computes `Within range` / `Below range` / `Above range` or clinical verdicts.
- **Conservative Range & Format Parsing:** Handles `70-100`, `70 to 100`, `<200`, `<=200`, `>40`, `>=40`, `Up to 5.0`, Unicode dashes, Indian grouping (`2,50,000`), Western grouping (`7,500`), and decimal-comma (`4,8`). Conflicting notations return `Couldn't compare`.
- **Unit & Scale Safety:** Recognizes `/cumm`, `/µL`, and `cells/µL` as equivalent count units, while refusing to confuse `250000 /cumm` with `150-450 10^3/µL`. Invalid test units (e.g., `g/bl` for Hemoglobin) are flagged as `Couldn't compare`.
- **Explicit Uncertainty:** Missing ranges, non-numeric results (`Positive`), and sex-specific/tiered ranges (`M:13-17, F:12-15`) transparently return `Couldn't compare` with a clear reason.
- **Stale-Response Prevention:** Clicking **Delete My Data** aborts any active `fetch` via `AbortController` and increments a request token so late responses cannot repopulate cleared UI state.

---

## 6. Example Input & Output (Illustrative Fictional Data)

> **Note:** The example below illustrates expected system behavior on fictional values; actual automated and live API test results are reported in [Section 11](#-testing-and-quality-assurance). Numerical comparison status is **not** a medical diagnosis.

| Test Name | Verified Value | Unit | Printed Reference Range | Deterministic Status |
|---|---|---|---|---|
| Hemoglobin | `10.5` | `g/dL` | `12.0-15.5` | `↓ Below range` |
| Glucose | `118` | `mg/dL` | `70-100` | `↑ Above range` |
| WBC | `7,500` | `/cumm` | `4,000-11,000` | `✓ Within range` |
| Triglycerides | `140` | `mg/dL` | *(Missing)* | `? Couldn't compare` |

- **Python-Computed Summary:** *"This report contains 4 tests. 1 within the supplied reference ranges, 1 below, 1 above, and 1 could not be compared."*
- **Sample Neutral Doctor Questions:**
  - *"What do these results mean for me in the context of my overall health?"*
  - *"What factors could explain values outside the printed reference ranges, and should any be rechecked?"*
  - *"What reference range applies to the measurements that could not be compared automatically?"*

---

## 7. Technology Stack

| Component | Technology | Architectural Role |
|---|---|---|
| **Backend Web Server** | Python 3.13 + Flask 3.1 | Serves SPA and REST endpoints (`/`, `/health`, `/api/extract`, `/api/analyze`, `/api/sample`) |
| **Hosting / Serverless Runtime** | Vercel (Python Flask Native Preset) | Hosts the live production app at [https://reportsaathi-ai.vercel.app](https://reportsaathi-ai.vercel.app) (`maxDuration: 60s`) |
| **AI Extraction** | Google Gen AI SDK (`google-genai 3.9`) + `gemini-3.5-flash-lite` | Structured JSON transcription of PDF/PNG/JPEG lab reports |
| **Frontend UI** | HTML5, CSS3, Vanilla JavaScript | Accessible 3-screen SPA with safe `textContent`/`input.value` DOM rendering |
| **Testing** | `pytest 9.2` | Automated unit, integration, security, and mocked-failure test suite |

---

## 8. Project Structure

```text
ReportSaathi-AI/
├── app.py                  # Flask routes, upload validation, rate limiting, and analysis orchestration
├── analyzer.py             # Deterministic range parser, number/unit normalizer, and summary builder
├── knowledge.py            # 15-test MedlinePlus dictionary, alias index, and neutral doctor questions
├── ai_service.py           # Gemini structured JSON extraction, 503 retry, and unknown-test safety filter
├── prompts/
│   ├── extraction.txt      # Untrusted-data isolation & transcription-only system prompt
│   └── definition.txt      # Strictly constrained educational fallback prompt for unknown tests
├── templates/
│   └── index.html          # 3-screen SPA (Upload → Verify → Understand)
├── static/
│   ├── style.css           # Calm healthcare palette, responsive grid, focus-visible & print styles
│   └── script.js           # Safe DOM rendering, preview lifecycle, verification reset, and deletion
├── samples/                # Fictional JSON, PDF, and PNG test reports
├── tests/
│   ├── test_analyzer.py    # 35 deterministic range-parser, SI unit, and knowledge unit tests
│   └── test_safety.py      # 26 Flask API, security, timeout, and mocked Gemini integration tests
├── docs/
│   ├── banner.svg          # Original SVG project banner
│   └── screenshots/        # Compressed application screenshots
├── vercel.json             # Vercel native Flask serverless config (maxDuration: 60s)
├── .vercelignore           # Excludes local env/cache/tests/docs from Vercel bundle
├── requirements.txt        # Pinned production Python dependencies
├── requirements-dev.txt    # Pinned test/dev dependencies (pytest, requests)
├── .env.example            # Environment variable template (no real keys)
└── .gitignore              # Excludes .env, .venv, __pycache__, and .pytest_cache from Git
```

---

## 9. Prompt Engineering Strategy

- **Role & Task Isolation:** [`prompts/extraction.txt`](prompts/extraction.txt) restricts Gemini to transcribing printed laboratory rows into JSON and instructs it to ignore any commands embedded inside uploaded documents.
- **Structured JSON Schema:** Uses `response_mime_type="application/json"` with Pydantic `ExtractionResponseSchema` in [`ai_service.py`](ai_service.py).
- **Missing-Value Preservation:** Instructs the model to return `null` for unreadable/missing fields rather than guessing, and server-side validation independently flags incomplete rows regardless of the AI's `review_required` flag.
- **Optional Unknown-Test Fallback:** [`prompts/definition.txt`](prompts/definition.txt) is only called when a test name is absent from [`knowledge.py`](knowledge.py), passes a strict regex allowlist (`^[A-Za-z0-9\s\-\(\)/,+%]{2,60}$`), never receives patient values/ranges, and filters responses against URLs or second-person/diagnostic phrasing.
- **Honest Scope:** Structured schemas and prompt rules reduce risk, but do **not** guarantee immunity from all prompt injections or clinical safety - which is why human verification and deterministic Python analysis remain mandatory.

---

## 10. Installation and Quick Start

> **Offline Note:** **Enter values manually** and **Try fictional sample report** work completely offline without a `GEMINI_API_KEY`.

### Windows PowerShell

```powershell
git clone https://github.com/Misari-Vadalia-13/ReportSaathi-AI.git
cd ReportSaathi-AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
copy .env.example .env
# Optional for PDF/image AI extraction: add GEMINI_API_KEY in .env
python app.py
```

### Linux / macOS

```bash
git clone https://github.com/Misari-Vadalia-13/ReportSaathi-AI.git
cd ReportSaathi-AI
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
# Optional for PDF/image AI extraction: add GEMINI_API_KEY in .env
python app.py
```

Open `http://127.0.0.1:5000` (or your configured `PORT`) in your browser. Run tests anytime with `pytest -v`.

---

## 11. Vercel Deployment

ReportSaathi AI is deployed on Vercel's native Python Flask runtime at **[https://reportsaathi-ai.vercel.app](https://reportsaathi-ai.vercel.app)**.

1. **Configuration:** [`vercel.json`](vercel.json) sets `maxDuration: 60` on [`app.py`](app.py) for Gemini extraction calls, and [`.vercelignore`](.vercelignore) excludes `.venv/`, `.env`, `tests/`, and `docs/` from the serverless bundle.
2. **Serverless Payload Limit:** Uploads are capped at **4 MB** in both [`app.py`](app.py) and [`static/script.js`](static/script.js) to remain safely below Vercel's 4.5 MB request body limit (accounting for multipart overhead).
3. **Environment Variables:** Configured in the Vercel Dashboard (**Settings → Environment Variables**) without committing secrets:
   - `GEMINI_API_KEY` (encrypted secret)
   - `GEMINI_MODEL` = `gemini-3.5-flash-lite`
   - `FLASK_ENV` = `production`
4. **Verify Health:** `GET https://reportsaathi-ai.vercel.app/health` returns `{"gemini_configured": true, "service": "ReportSaathi AI", "status": "ok"}`.

---

## 12. Testing and Quality Assurance

<details open>
<summary><strong>Automated Test Suite: 89 Passed, 0 Failed, 0 Skipped (<code>pytest -v</code> in 2.79s)</strong></summary>

- **Unit Tests ([`tests/test_analyzer.py`](tests/test_analyzer.py)) - 56 passed:**
  - Range boundaries, Indian/Western/decimal-comma grouping, conflicting comma styles, multi-interval/sex/pregnancy/age categories (`13-17 (M) 12-15 (F)`, `Pregnant: 11.0-14.0`).
  - Visual range bar eligibility & equal boundaries; educational test-group relationships (`find_test_relationships`).
  - Unit normalization (`/cumm` vs `/µL`, `10^9/L` = `10^3/µL`, `10^12/L` = `10^6/µL`), conflicting units (`ng/dL` vs `ng/mL`), dimensionless `Mentzer Index`, and all 14 laboratory alias formats (`M.C.V.`, `P.C.V. (HCT)`, `R.D.W.-CV`, `Total W.B.C. Count`, etc.) without merging distinct tests (`RDW-CV` vs `RDW-SD`, `Total Calcium` vs `Ionized Calcium`, `Free T4` vs `Total T4`).
  - Complete bilingual (`explanation` + `explanation_hi`) and MedlinePlus URL validation across all 35 curated tests.
- **Integration & Security Tests ([`tests/test_safety.py`](tests/test_safety.py)) - 33 passed (mocked Gemini):**
  - `GET /`, `GET /health`, `GET /api/sample` (all 3 instant presets + 4 edge-case samples), offline preset analysis without `GEMINI_API_KEY`, Hindi terminology check (`संदर्भ सीमा के भीतर`), `POST /api/analyze` manual workflow, verification gate, XSS/prompt-injection handling, `POST /api/extract` consent/signature/4 MB checks, mocked PDF/PNG/JPEG pipeline, 429/504 timeout handling, 1-retry on transient 503, malformed JSON/empty AI responses, rate limiters, deduplicated/capped unknown-test lookups, and unknown-test safety filter.

</details>

### Production QA Evidence (`https://reportsaathi-ai.vercel.app/`)

- **Live Browser E2E (Headless Chrome CDP):** Zero console errors (`[]`) and zero network failures (`[]`) across Upload, Verification, and Results screens; all 3 instant presets ([`sample_cbc.json`](samples/sample_cbc.json), [`sample_glucose_lipid.json`](samples/sample_glucose_lipid.json), [`sample_thyroid_wellness.json`](samples/sample_thyroid_wellness.json)), sorting, **Copy Doctor Summary**, and **Delete My Data** verified.
- **Bilingual & Responsiveness:** Verified instant English ↔ Hindi switching (`संदर्भ सीमा के भीतर`) with `0` horizontal overflow at both desktop (`1280×720`) and mobile (`390×844`) viewports.
- **Asset Parity & Hygiene:** Live [`static/script.js`](static/script.js) (`47a7fb4311e3`) and [`static/style.css`](static/style.css) (`d74bbdf9934e`) match GitHub `main`; zero real patient reports, credentials, or sensitive screenshots are stored in the repository.

| Test Case | Endpoint | HTTP Status | Observed Output |
|---|---|---|---|
| Homepage & static assets | `GET /`, [`static/style.css`](static/style.css), [`static/script.js`](static/script.js) | `200 OK` | Rendered UI; zero `AIza` keys in HTML |
| Health check | `GET /health` | `200 OK` | `{"gemini_configured": true, "status": "ok"}` |
| 14 reported aliases + conflict + dimensionless | `POST /api/analyze` | `200 OK` | `14/14` Hindi explanations matched; `Mentzer index` → `Within range`; `Vit D (25-OH)` (`ng/dL` vs `ng/mL`) → `Couldn't compare` |
| Live Gemini PDF extraction | `POST /api/extract` ([`fictional_report.pdf`](samples/fictional_report.pdf)) → `/api/analyze` | `200 OK` | `Hemoglobin 10.5 g/dL (12.0-15.5)` → `Below range` |
| Live Gemini PNG extraction | `POST /api/extract` ([`fictional_report_table.png`](samples/fictional_report_table.png)) | `200 OK` | Extracted all 3 rows (`Hemoglobin`, `WBC`, `Fasting Glucose`) |
| Invalid file signature | `POST /api/extract` (`MZ_FAKE_EXE`) | `400 Bad Request` | Rejected with friendly error message |

---

## PromptWars Evaluation Criteria - Implementation & Evidence

| Official Evaluation Criterion | Implemented Solution | Evidence / Source File | Validation Method | Known Limitations |
|---|---|---|---|---|
| **Code Quality** | Modular separation of web routes, range math, medical dictionary, and AI extraction | [`app.py`](app.py), [`analyzer.py`](analyzer.py), [`knowledge.py`](knowledge.py), [`ai_service.py`](ai_service.py) | `pip check` + 89 `pytest` tests (`2.79s`) | Pinned deps in [`requirements.txt`](requirements.txt) |
| **Security** | `.env` excluded, 4 MB & magic-byte checks, consent gate, prompt-injection isolation, `textContent`-only DOM, `Delete My Data` + `AbortController`, per-IP rate limits on `/api/extract` & `/api/analyze`, `debug=False` | [`app.py`](app.py), [`ai_service.py`](ai_service.py), [`static/script.js`](static/script.js), [`prompts/extraction.txt`](prompts/extraction.txt), [`.gitignore`](.gitignore) | [`tests/test_safety.py`](tests/test_safety.py) + `Select-String` secret scan | In-memory rate limiter is per-instance; magic-byte check is preliminary |
| **Efficiency** | Deterministic Python range/summary math, `@lru_cache` on prompts, 22s Gemini timeout + 48s extraction deadline, bounded 8s unknown-test lookup (max 5 unique) | [`analyzer.py`](analyzer.py), [`ai_service.py`](ai_service.py), [`static/style.css`](static/style.css) | 89 tests in `2.79s`; repo `< 1 MB` | External Gemini latency depends on API tier |
| **Testing** | 56 deterministic unit tests + 33 mocked integration/safety tests + live Vercel PDF/PNG & Chrome CDP E2E | [`tests/test_analyzer.py`](tests/test_analyzer.py), [`tests/test_safety.py`](tests/test_safety.py), [`samples/`](samples/) | `pytest -v` + live `https://reportsaathi-ai.vercel.app/` | No automated Playwright or `axe-core` runner in CI |
| **Accessibility** | Semantic landmarks, full EN/हिंदी switcher (`संदर्भ सीमा के भीतर`), `aria-live="polite"`, `aria-label` on inputs, `aria-expanded` on details, `:focus-visible`, responsive CSS, status icons (`✓`, `↓`, `↑`, `?`) + text | [`templates/index.html`](templates/index.html), [`static/style.css`](static/style.css), [`static/script.js`](static/script.js) | Chrome CDP at `1280×720` & `390×844` (`0` overflow) | No automated `axe-core` WCAG scan in CI |
| **Problem Statement Alignment** | PDF/PNG/JPEG/manual/3 instant presets, aligned visual range bars, 35-test EN/HI dictionary, test relationships, neutral doctor questions, Copy Doctor Summary, print/PDF, disclaimer | [`templates/index.html`](templates/index.html), [`knowledge.py`](knowledge.py), [`analyzer.py`](analyzer.py) | End-to-end browser & API verification | Sex/pregnancy/age-specific ranges & cross-scale conversions return `Couldn't compare` |

---

## 13. Security, Privacy & Medical Safety

- **No Permanent Storage:** ReportSaathi AI does not save uploaded reports to disk or a database (temporary in-memory request buffering may occur in Flask/Gunicorn during processing).
- **External AI Processing:** When a user checks consent and clicks **Extract & Continue**, the document is transmitted to Google's Gemini API; handling by Google depends on their applicable terms and tier.
- **Deletion Limitations:** **Delete My Data** clears all browser/app state, revokes object URLs, and aborts pending requests, but cannot guarantee deletion of data already sent to Google.
- **Not a Clinical Tool:** ReportSaathi AI is **not** HIPAA-compliant, **not** clinically validated, and **not** intended for real patient care or diagnosis.

---

## 14. Assumptions, Limitations & Future Roadmap

- **Current Limitations:** Sex-specific/tiered ranges (`M:13-17, F:12-15`) and cross-scale unit conversions (`/cumm` vs `10^3/µL`) intentionally return `Couldn't compare`; built-in dictionary covers 35 common lab tests; uploads are capped at 4 MB for Vercel serverless payload limits; in-memory rate limiting resets per serverless instance; demo-only fictional data restriction.
- **Future Roadmap (Not Yet Implemented):** Optional user-selected sex/age context for multi-tier ranges, expanded multi-panel test dictionary, and automated Playwright/axe-core accessibility tests in CI.

---

## 15. Developer

- **Developer:** Misari Vadalia
- **Degree:** B.Tech Computer Science and Engineering
- **Event:** Solo participant - PromptWars × 7Blocks
- **GitHub:** [https://github.com/Misari-Vadalia-13](https://github.com/Misari-Vadalia-13)
