# Automated AI Executive Reporting Pipeline

An end-to-end Python automation pipeline that extracts raw weekly sales data from Excel, cleans and validates key performance indicators (KPIs), generates week-over-week comparison charts, writes a structured executive briefing using the **Google Gemini API**, and automatically emails stakeholders every Monday morning via **GitHub Actions** and **Resend**.

---

## Architecture & Workflow

```text
[Excel Data Source (sales_data.xlsx)]
                 │
                 ▼
[Data Processor (Pandas & OpenPyXL)] ──► Cleans rows, calculates WoW KPIs
                 │
        ┌────────┴────────┐
        ▼                 ▼
[Chart Generator]   [AI Analyst (Gemini API)]
  (Matplotlib)        ──► Writes HTML summary with strict anti-hallucination rules
        │                 │
        └────────┬────────┘
                 ▼
[Email Dispatcher (Resend API)] ──► Sends HTML briefing + PNG chart attachment
                 ▲
                 │
[GitHub Actions Cron Scheduler] ──► Triggers automatically every Monday at 08:00 UTC
```

---

## Key Features
* **Automated Data Ingestion & Cleaning:** Reads raw Excel workbooks (`data/sales_data.xlsx`), standardizes column headers, removes duplicates, coerces data types, and computes Week-over-Week (WoW) revenue and order metrics.
* **Dynamic Visual Reporting:** Programmatically builds clean, executive-ready grouped bar charts comparing current-week vs. previous-week category performance using `Matplotlib`.
* **Guardrailed AI Narrative:** Feeds verified summary metrics into `gemini-3.5-flash-lite` with strict prompt constraints so the model highlights top performers, flags significant category drops, and suggests concrete next steps without fabricating figures.
* **Zero-Maintenance Cloud Scheduling:** Runs completely serverless on a weekly schedule using **GitHub Actions** (`cron: '0 8 * * 1'`) and delivers reports via the **Resend REST API**.

---

## Tech Stack
* **Language:** Python 3.11+
* **Data Processing:** Pandas, OpenPyXL
* **Visualization:** Matplotlib
* **Generative AI:** Google GenAI SDK (`gemini-3.5-flash-lite`)
* **Email Delivery:** Resend API (`requests`)
* **CI/CD & Orchestration:** GitHub Actions

---

## Project Structure
```text
automated-executive-reporter/
├── .github/
│   └── workflows/
│       └── weekly_report.yml     # Automated Monday cron schedule & manual trigger
├── data/
│   └── sales_data.xlsx           # Structured input dataset (date, category, revenue, orders)
├── src/
│   ├── data_processor.py         # Extracts, cleans, and aggregates WoW KPIs
│   ├── chart_generator.py        # Generates high-DPI category comparison chart
│   ├── ai_analyst.py             # Generates HTML executive summary via Gemini API
│   └── email_sender.py           # Dispatches HTML email & chart attachment via Resend
├── main.py                       # Pipeline orchestrator
├── requirements.txt              # Project dependencies
└── .gitignore                    # Excludes .env and temporary artifacts
```

---

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com
cd automated-executive-reporter
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory for local testing:
```env
GEMINI_API_KEY=your_google_ai_studio_api_key
RESEND_API_KEY=your_resend_api_key
RECIPIENT_EMAIL=your_verified_email@example.com
```

### 4. Run Locally
```bash
python main.py
```

### 5. Automate via GitHub Actions
1. Go to your GitHub repository **Settings** → **Secrets and variables** → **Actions**.
2. Add the following three **Repository Secrets**:
   * `GEMINI_API_KEY`
   * `RESEND_API_KEY`
   * `RECIPIENT_EMAIL`
3. Open the **Actions** tab and click **Run workflow** to test immediately, or let it run automatically every Monday.
