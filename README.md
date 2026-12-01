# AI Enterprise Intelligence Platform

A Streamlit-based business analytics prototype that explores sales, profit, customer, inventory, marketing and employee datasets, with Plotly visualizations, downloadable reports and optional Gemini-generated business commentary.

## Implemented areas
- KPI and sales analytics over the included CSV datasets.
- Customer, product, inventory and employee views.
- Forecast visualization from the generated `reports/sales_forecast.csv` artifact.
- CSV, Excel and PDF report exports.
- Gemini-backed executive commentary when an API key is configured.
- Role-labelled demo login and activity logging.

## Run locally
```bash
python -m venv .venv
```
Activate the environment and install dependencies:
```bash
pip install -r requirements.txt
```
Set the API key and demo passwords as environment variables before starting the app.

**Windows PowerShell**
```powershell
$env:GEMINI_API_KEY='your-key'
$env:DEMO_ADMIN_PASSWORD='set-a-strong-password'
$env:DEMO_MANAGER_PASSWORD='set-a-strong-password'
$env:DEMO_ANALYST_PASSWORD='set-a-strong-password'
streamlit run app.py
```

**macOS / Linux**
```bash
export GEMINI_API_KEY='your-key'
export DEMO_ADMIN_PASSWORD='set-a-strong-password'
export DEMO_MANAGER_PASSWORD='set-a-strong-password'
export DEMO_ANALYST_PASSWORD='set-a-strong-password'
streamlit run app.py
```

The application now ships without default login passwords. If the environment variables are not set, the corresponding demo account cannot authenticate. This is not production authentication: use a managed identity provider, password hashing, session hardening, authorization checks on every action, and audit-log protection before any public or enterprise deployment.

## Data and AI limitations
The committed datasets are project samples, not a live enterprise database. Gemini output is generated from KPI values supplied in the prompt; it is not an independently verified business forecast or source-grounded audit. Validate all generated recommendations. Forecast artifacts depend on the pipeline that created them and should be evaluated before operational use.

## Tech stack
Python · Streamlit · Pandas · Plotly · Google Gemini API · scikit-learn/Prophet (where used) · ReportLab · OpenPyXL

## Author
**Sharau Jagtap** · [GitHub](https://github.com/sharau09)
