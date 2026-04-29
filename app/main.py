from __future__ import annotations

import streamlit as st
import plotly.express as px

from app.utils import (
    COUNTRY_FILES,
    METRICS,
    available_metrics,
    infer_region_column,
    load_selected_countries,
    summary_table,
    top_regions_table,
)

st.set_page_config(
    page_title="Cross-Country Solar Dashboard",
    page_icon="☀️",
    layout="wide",
)

st.markdown(
    """
<style>
    .stApp {
        background:
            radial-gradient(circle at top right, rgba(235, 181, 52, 0.18), transparent 26%),
            radial-gradient(circle at bottom left, rgba(22, 111, 115, 0.12), transparent 22%),
            linear-gradient(180deg, #07131f 0%, #0b1d2b 50%, #f5f1e8 50%, #f5f1e8 100%);
    }
    .hero {
        background: linear-gradient(135deg, rgba(7, 19, 31, 0.96), rgba(18, 44, 64, 0.92));
        color: #f8f3e7;
        padding: 1.4rem 1.6rem;
        border-radius: 1.25rem;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 0 18px 40px rgba(4, 15, 24, 0.22);
    }
    .hero h1 {
        margin: 0 0 0.35rem 0;
        font-size: 2.2rem;
    }
    .hero p {
        margin: 0;
        color: rgba(248, 243, 231, 0.82);
        font-size: 1.02rem;
    }
    .metric-card {
        background: rgba(255, 255, 255, 0.82);
        border: 1px solid rgba(6, 18, 29, 0.08);
        border-radius: 1rem;
        padding: 1rem 1.1rem;
        box-shadow: 0 12px 30px rgba(11, 29, 43, 0.08);
    }
    .section-title {
        color: #0b1d2b;
        font-weight: 700;
        letter-spacing: 0.02em;
        margin-bottom: 0.5rem;
    }
    .stDataFrame, .stPlotlyChart {
        background: transparent;
    }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="hero">
    <h1>Cross-Country Solar Comparison</h1>
    <p>Compare Benin, Sierra Leone, and Togo on irradiance, variability, and regional concentration using local cleaned CSV exports.</p>
</div>
""",
    unsafe_allow_html=True,
)

st.write("")

country_options = list(COUNTRY_FILES.keys())
selected_countries = st.sidebar.multiselect(
    "Countries",
    options=country_options,
    default=country_options,
    help="Select the countries to compare.",
)
metric = st.sidebar.selectbox("Primary metric", options=METRICS, index=0)
top_n = st.sidebar.slider("Top regions per country", min_value=3, max_value=15, value=8, step=1)
show_points = st.sidebar.checkbox("Show boxplot points", value=False)

st.sidebar.caption("Expected CSV locations: data/ or notebooks/data/")

if not selected_countries:
    st.warning("Choose at least one country to continue.")
    st.stop()

try:
    data = load_selected_countries(selected_countries)
except FileNotFoundError as error:
    st.error(str(error))
    st.info(
        "Place the cleaned CSV files locally under data/ or notebooks/data/, then refresh the app."
    )
    st.stop()

available = available_metrics(data)
missing_metrics = [column for column in METRICS if column not in available]

if missing_metrics:
    st.warning(f"Missing metrics in the loaded data: {', '.join(missing_metrics)}")

st.markdown('<div class="section-title">Overview</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Countries selected", len(selected_countries))
with col2:
    st.metric("Rows loaded", f"{len(data):,}")
with col3:
    region_column = infer_region_column(data)
    st.metric("Region column", region_column or "Not found")

summary = summary_table(data)

if not summary.empty:
    st.markdown('<div class="section-title">Metric Summary</div>', unsafe_allow_html=True)
    st.dataframe(summary, use_container_width=True, hide_index=True)

plot_col, table_col = st.columns([1.4, 1])
with plot_col:
    st.markdown('<div class="section-title">Distribution Comparison</div>', unsafe_allow_html=True)
    plot_frame = data.dropna(subset=[metric]) if metric in data.columns else data.copy()
    if metric in plot_frame.columns and not plot_frame.empty:
        fig = px.box(
            plot_frame,
            x="Country",
            y=metric,
            color="Country",
            points="all" if show_points else False,
            color_discrete_sequence=["#0b7285", "#f59f00", "#c92a2a"],
            category_orders={"Country": selected_countries},
        )
        fig.update_layout(
            template="plotly_white",
            height=520,
            margin=dict(l=10, r=10, t=20, b=10),
            legend_title_text="Country",
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info(f"{metric} is not available in the loaded data.")

with table_col:
    st.markdown('<div class="section-title">Top Regions</div>', unsafe_allow_html=True)
    regions = top_regions_table(data, metric, top_n=top_n)
    if regions.empty:
        st.info("No region-level breakdown was found in the loaded data.")
    else:
        st.dataframe(regions, use_container_width=True, hide_index=True)

st.markdown('<div class="section-title">Coverage Check</div>', unsafe_allow_html=True)
st.caption(
    "This dashboard intentionally keeps data local. It reads cleaned CSVs from the repository workspace and never ships the dataset with the app."
)
