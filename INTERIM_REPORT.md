# Solar Data Discovery — Week 0 Interim Report

## 1. Challenge Context and Objective
This Week 0 update documents initial setup and exploratory analysis work performed on the repository `climate-challenge-week0`. The focus is on exploring solar farm / environmental measurements from Ethiopia and preparing reproducible artifacts to support later comparative analysis and visualization for MoonLight Energy Solutions.

Primary goals for this phase:
- Establish a reproducible development environment
- Perform structured exploratory data analysis (EDA) on the available Ethiopia dataset
- Produce a cleaned dataset and notebooks that can be extended to cross-country comparison later

## 2. Task 1 — Git & Environment Setup (Current Repository State)

### 2.1 Repository and Local Setup
Repository folder: `climate-challenge-week0` (local workspace). Key project files and folders present now:

- `requirements.txt` — dependency manifest
- `README.md` — project overview and basic usage
- `app/` — application code (contains `main.py`, `utils.py`)
- `notebooks/` — analysis notebooks including `ethiopia_eda.ipynb`
- `data/` — contains cleaned CSV `ethiopia_clean.csv`
- `scripts/`, `src/`, `tests/` — supporting folders

I used a Python virtual environment pattern (e.g., `python -m venv .venv`) and `requirements.txt` to capture dependencies for reproducibility.

### 2.2 Version Control & Workflow
- The repository follows a modular structure that keeps analysis, app code, and data separate.
- Large data files and generated artifacts are excluded from version control via `.gitignore` (confirm `.gitignore` contains `data/`, `*.csv`, and notebook checkpoints if appropriate).

Notes: There is no active CI workflow detected in this repo root (`.github/workflows/` not present). Adding a minimal GitHub Actions job to validate environment and run tests is recommended.

### 2.3 Dependencies
Dependencies are tracked in `requirements.txt`. Core packages used in notebooks and app code include `pandas`, `numpy`, `matplotlib`, and `seaborn`. If you plan dashboarding or web UI, add `streamlit` or `dash` as needed.

### 2.4 Documentation
`README.md` contains setup guidance and a project overview. Consider adding a short developer README with environment and test commands.

Task 1 Summary
- Reproducible environment pattern present (`requirements.txt`, venv recommended)
- Repository organized into `app/`, `notebooks/`, `data/`, `scripts/`, and `tests/`
- CI is not yet configured; recommend adding GitHub Actions

## 3. Task 2 — Data Profiling, Cleaning & EDA (Ethiopia dataset)

### 3.1 Workflow Organization
- Analysis notebook: `notebooks/ethiopia_eda.ipynb` (analysis is modular and reproducible in notebooks)
- Cleaned dataset: `data/ethiopia_clean.csv` (kept out of VCS if large)
- Branching: use a branch such as `eda-ethiopia` for iterative EDA work

### 3.2 Data Understanding (Ethiopia dataset)
The dataset contains environmental and solar-related measurements (example columns typically observed): GHI, DNI, DHI, module temperatures (TModA/TModB), ambient temperature (`Tamb`), relative humidity (`RH`), atmospheric pressure (`BP`), precipitation, wind speed/gust/direction, cleaning flags, and timestamps.

Initial inspection steps used in `ethiopia_eda.ipynb`:
- `df.info()` to check schema and types
- `df.describe()` for summary statistics
- `df.isna().sum()` to profile missingness

Preliminary observations:
- Missing values appear in wind-related variables and occasional irradiance readings
- Strong diurnal patterns expected in irradiance (GHI/DNI/DHI)

### 3.3 Cleaning Strategy
Key cleaning steps implemented/planned:
- Outlier detection via Z-score on irradiance and wind variables (flagging |Z| > 3)
- Median imputation for isolated missing values on core numeric fields (evaluate impact before bulk application)
- Time-based consistency checks (e.g., no negative irradiance, reasonable daily cycles)

Export
- Cleaned CSV available at `data/ethiopia_clean.csv` for downstream analysis. Keep raw data excluded from VCS.

### 3.4 Time Series and Pattern Analysis
Planned and partially implemented visualizations in the notebook:
- Line plots of GHI/DNI/DHI over time (daily cycles)
- Temperature trends and module-temperature comparison

### 3.5 Impact Analysis & Relationships
Planned checks included:
- Compare model/module outputs (`ModA` vs `ModB`) before and after cleaning
- Correlation heatmap for irradiance and temperature variables
- Scatter plots: wind vs GHI, RH vs irradiance/temperature

### 3.6 Distribution and Environmental Visuals
Implemented/Planned visuals:
- Histograms for GHI and wind speed
- Wind rose plots (if wind-direction granularity available)
- Bubble charts showing GHI vs temperature (bubble size = RH)

Task 2 Summary
- The notebook documents exploratory steps and a repeatable cleaning approach
- Cleaned dataset is available at `data/ethiopia_clean.csv`

## 4. Forward Plan (Task 3 & Dashboard)

### 4.1 Cross-Region Comparison
Next steps to enable cross-country comparison:
- Gather additional country datasets (Benin, Sierra Leone, Togo) into the same schema
- Normalise timestamps and variable names
- Produce comparison visuals: boxplots, summary stats, and statistical tests (ANOVA / Kruskal–Wallis as appropriate)

Current status: only Ethiopia data is present in the repo; cross-country work is pending acquisition of other datasets.

### 4.2 Streamlit Dashboard (Optional)
Planned features for a lightweight dashboard:
- Country selection and date-range filters
- Interactive time-series and distribution plots
- Summary metrics panel

## 5. Recommendations & Next Actions
- Add a minimal CI workflow (`.github/workflows/ci.yml`) to install `requirements.txt` and run basic notebook linting or unit tests.
- Add a `dev-requirements.txt` with testing/formatting tools (e.g., `pytest`, `ruff`, `pre-commit`).
- If cross-country comparison is required, create a `data-ingest/` script that normalizes incoming CSVs to the project schema.

## 6. Interim Conclusion
The repository provides a clear starting point for solar data analysis focused on Ethiopia. Environment dependencies and notebooks are in place; next steps are CI setup, gathering additional country data, and building interactive visualizations or a dashboard.

---
Report generated from the current workspace structure in `climate-challenge-week0` on 2026-04-28.
