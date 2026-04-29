from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd

COUNTRY_FILES = {
    "Benin": "benin_clean.csv",
    "Sierra Leone": "sierra_leone_clean.csv",
    "Togo": "togo_clean.csv",
}

METRICS = ["GHI", "DNI", "DHI"]
REGION_CANDIDATES = [
    "Region",
    "region",
    "ZONE",
    "Zone",
    "State",
    "state",
    "Province",
    "province",
    "District",
    "district",
    "ADM1",
    "admin1",
]


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def candidate_paths(filename: str) -> list[Path]:
    root = project_root()
    candidates = [
        root / "data" / filename,
        root / "notebooks" / "data" / filename,
        root / "notebooks" / filename,
        root / filename,
    ]
    unique_candidates: list[Path] = []
    seen: set[str] = set()
    for path in candidates:
        key = str(path).lower()
        if key not in seen:
            unique_candidates.append(path)
            seen.add(key)
    return unique_candidates


def resolve_country_path(country: str) -> Path:
    filename = COUNTRY_FILES[country]
    for path in candidate_paths(filename):
        if path.exists():
            return path
    checked = "\n".join(f"- {path}" for path in candidate_paths(filename))
    raise FileNotFoundError(f"Could not find the cleaned CSV for {country}. Checked:\n{checked}")


def load_country_data(country: str) -> pd.DataFrame:
    path = resolve_country_path(country)
    frame = pd.read_csv(path)
    frame.columns = [column.strip() for column in frame.columns]
    if "Country" not in frame.columns:
        frame["Country"] = country
    frame["Country"] = frame["Country"].fillna(country)
    frame["SourceFile"] = path.name
    return frame


def load_selected_countries(countries: Iterable[str]) -> pd.DataFrame:
    frames = [load_country_data(country) for country in countries]
    return pd.concat(frames, ignore_index=True, sort=False)


def infer_region_column(frame: pd.DataFrame) -> str | None:
    for column in REGION_CANDIDATES:
        if column in frame.columns:
            return column
    return None


def available_metrics(frame: pd.DataFrame) -> list[str]:
    return [metric for metric in METRICS if metric in frame.columns]


def summary_table(frame: pd.DataFrame) -> pd.DataFrame:
    metrics = available_metrics(frame)
    if not metrics:
        return pd.DataFrame()
    summary = frame.groupby("Country")[metrics].agg(["mean", "median", "std"]).round(2)
    summary.columns = [f"{metric}_{stat}" for metric, stat in summary.columns]
    return summary.reset_index()


def top_regions_table(frame: pd.DataFrame, metric: str, top_n: int = 10) -> pd.DataFrame:
    region_column = infer_region_column(frame)
    if region_column is None or metric not in frame.columns:
        return pd.DataFrame()
    ranked = (
        frame.groupby(["Country", region_column], dropna=False)[metric]
        .mean()
        .reset_index()
        .rename(columns={region_column: "Region", metric: f"Average {metric}"})
        .sort_values(["Country", f"Average {metric}"], ascending=[True, False])
    )
    return ranked.groupby("Country", group_keys=False).head(top_n).reset_index(drop=True)
