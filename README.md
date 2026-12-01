# AI Enterprise Intelligence Platform

An interactive Streamlit business-analytics prototype that brings together sample enterprise datasets, KPI exploration, visual reporting and optional Gemini-generated commentary. The project demonstrates how analytics workflows can be organized into a single business-facing interface.

## Business areas
- Sales and profitability analysis.
- Customer and product performance.
- Inventory and marketing indicators.
- Employee-related sample analytics.
- Forecast artifact visualization.
- Downloadable CSV, Excel and PDF reports.
- Optional Gemini-assisted commentary based on supplied KPI context.

## Run locally
```bash
git clone https://github.com/sharau09/AI_Enterprise_Intelligence_Platform.git
cd AI_Enterprise_Intelligence_Platform
python -m venv .venv
```
Activate the environment and install dependencies:
```bash
pip install -r requirements.txt
```

Configure secrets through environment variables before launch. For example, in PowerShell:
```powershell
$env:GEMINI_API_KEY='your-key'
$env:DEMO_ADMIN_PASSWORD='choose-a-password'
$env:DEMO_MANAGER_PASSWORD='choose-a-password'
$env:DEMO_ANALYST_PASSWORD='choose-a-password'
streamlit run app.py
```
On macOS/Linux use `export NAME=value` for each variable.

## Tech
Python · Streamlit · Pandas · Plotly · Google Gemini API · scikit-learn / Prophet (where used) · ReportLab · OpenPyXL

## AI and data notes
The committed CSV files are sample project data, not a live enterprise database. Gemini commentary is generated from KPI context passed to the model; it is not an independently verified audit, forecast or source-of-truth business decision. Validate outputs before relying on them. Forecast artifacts require separate evaluation before operational use.

## Security and deployment
The role-labelled login is a demonstration mechanism, not production identity management. Do not expose it as enterprise authentication without a managed identity provider, password hashing, session protection, authorization checks, secure audit logging and deployment hardening. Keep API keys and passwords out of source control.

## Author
**Sharau Jagtap** · [GitHub](https://github.com/sharau09)
