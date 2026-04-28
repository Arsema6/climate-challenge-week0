# Ethiopia EDA Notebook

This folder contains the exploratory notebook for the Ethiopia solar and weather dataset:

- Notebook: [ethiopia_eda.ipynb](ethiopia_eda.ipynb)
- Supporting data: `ethiopia.csv`
- Cleaned export: `data/ethiopia_clean.csv`

## Purpose

The notebook is built for Task 2: Data Profiling, Cleaning & EDA. It profiles the dataset end to end, applies basic cleaning, and explores the strongest available relationships so the data is ready for comparison and region-ranking work.

## What The Notebook Covers

The current notebook walks through these stages:

1. Load the dataset and create a timestamp for time-based analysis.
2. Generate summary statistics and a missing-value report.
3. Detect outliers with Z-scores and apply median imputation for missing values in key numeric columns.
4. Export a cleaned dataset to `data/ethiopia_clean.csv`.
5. Explore time series patterns, correlations, distributions, and scatter relationships.
6. Review temperature, humidity, and pressure relationships with charts.

## Notes About The Dataset

Some task columns such as `GHI`, `DNI`, `DHI`, `ModA`, `ModB`, `TModA`, `TModB`, and `WD` are not available in the current dataset. The notebook documents the closest usable mappings and clearly flags which requested plots cannot be produced directly from the data.

Used mappings include:

- `T2M` for temperature (`Tamb`)
- `WS2M` for wind speed (`WS`)
- `WS2M_MAX` for gust-like wind behavior (`WSgust`)
- `RH2M` for relative humidity (`RH`)
- `PS` for barometric pressure (`BP`)

## Outputs

The notebook is expected to produce:

- Summary statistics and missing-value tables
- Z-score based outlier flags
- Time series line charts
- Correlation heatmaps
- Scatter plots and histograms
- Bubble charts for multivariate comparison
- A cleaned CSV export in `data/`

## Working Rule

Do not commit generated CSV outputs. Keep `data/` ignored in git, and regenerate the cleaned file locally when needed.

## Run Order

Open `ethiopia_eda.ipynb` and run the cells from top to bottom after installing dependencies from the project root.
