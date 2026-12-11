# Employee Attendance & Payroll Analysis

**Fasal Rahman P | Data Analytics Portfolio**  
Python · Pandas · SQL · SQLite · Excel · Streamlit · Power BI build guide

This is a reconstructed portfolio demonstration based on the project description, using fully synthetic data generated with a fixed seed. No real business or employee data is used.

[![Analytics checks](https://github.com/FasalRahman46/Employee-Attendance-Payroll-Analysis/actions/workflows/tests.yml/badge.svg)](https://github.com/FasalRahman46/Employee-Attendance-Payroll-Analysis/actions/workflows/tests.yml)

## Business objective
Workforce attendance, absenteeism, overtime and departmental payroll reporting.

## Data model and quality
Employees: one fictional employee ID. Attendance: one employee per scheduled weekday. Payroll: one employee/month.
The generator deliberately adds duplicate rows, inconsistent text casing and an invalid record. The pipeline normalizes values, removes duplicate keys, quarantines invalid records, joins dimensions, calculates metrics and writes an auditable row reconciliation. `outputs/quality.json` shows input, accepted, rejected and duplicate counts. `outputs/rejected_*.csv` records rejected input rows. SQL views independently aggregate cleaned data.

## Findings (synthetic data only)
60 employees; 15,660 scheduled person-days; 14,209 present; 663 absent; 788 paid leave. Attendance rate 90.73%; absence rate 4.23%. Gross payroll AED 6,437,277.61; 14,237 overtime hours. Review department-level absence and overtime costs before considering workload changes.

## Quick start (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe generate_data.py
.\.venv\Scripts\python.exe pipeline.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Open http://localhost:8501. On macOS/Linux, substitute `.venv/bin/python`. To use SQL, open `outputs/analytics.sqlite` with SQLite or a database browser and query the views in `analysis.sql`.

## Deliverables
- `generate_data.py`: reproducible data generation
- `pipeline.py`: cleaning, ETL, metrics and SQL database generation
- `analysis.sql`: reusable SQLite views
- `app.py`: interactive Streamlit dashboard with filters and CSV download
- `data/raw/` and `data/clean/`: synthetic inputs and prepared tables
- `outputs/`: CSV reports and JSON quality/metrics. SQLite database is regenerated and ignored in Git
- `powerbi/BUILD_GUIDE.md`: DAX measures and model/report instructions
- `tests/`: four automated data reconciliation tests
- `.github/workflows/tests.yml`: automated pipeline and tests on push/PR

## Assumptions and limitations
Fictional 2025 weekdays, no holidays or employee PII; payroll is a simplified demonstration, not UAE labour law or an operational payroll calculator. All scheduled weekdays must have a record; paid leave is paid, but not counted as presence. Native Power BI PBIX is not included. Local ETL and SQL tests passed; all four automated tests also passed in [GitHub Actions](https://github.com/FasalRahman46/Employee-Attendance-Payroll-Analysis/actions/runs/48784976729) on December 11, 2026. Generated CSV and JSON outputs match the prepared archive. Browser-based Streamlit validation is separate.

## Download and reproducibility
Use GitHub's Code > Download ZIP to download the source and synthetic CSV/JSON outputs. The original full portfolio archive supplied separately includes the Excel summary workbook, dashboard preview PNG and local SQLite database. Those binary files are not tracked in this repository. Run the pipeline to rebuild the SQLite database. CI uses pandas 2.2.3 and NumPy 2.3.5 to reproduce the prepared datasets.
