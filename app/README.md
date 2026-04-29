# Cross-Country Solar Dashboard (Streamlit)

This directory contains a minimal Streamlit application to compare solar irradiance across countries.

Run locally:

1. Install dependencies: `pip install -r requirements.txt` (ensure `streamlit` and `plotly` are installed).
2. From the project root run: `streamlit run app/main.py`.

Notes:
- The app reads cleaned CSVs from `data/` or `notebooks/data/` (keep `data/` in .gitignore).
- The dashboard is intentionally data-local and does not include any dataset files.
