import pandas as pd
import plotly.express as px
import streamlit as st

from core.correlation import analyze_correlation
from core.dataset_loader import DatasetLoadError, load_csv
from core.duplicates import analyze_duplicates
from core.health_score import calculate_health_score
from core.imbalance import analyze_imbalance
from core.missing_values import analyze_missing
from core.outliers import analyze_outliers
from core.profiling import get_overview
from core.recommendations import generate_recommendations


def show_table(rows, empty_message):
    if rows:
        st.dataframe(pd.DataFrame(rows))
    else:
        st.success(empty_message)


st.title("Dataset Detective")
file = st.file_uploader("Upload a CSV file", type="csv")

if file is None:
    st.stop()

try:
    df = load_csv(file)
except DatasetLoadError as error:
    st.error(str(error))
    st.stop()

overview = get_overview(df)
health = calculate_health_score(df)

col1, col2, col3 = st.columns(3)
col1.metric("Rows", overview["rows"])
col2.metric("Columns", overview["columns"])
col3.metric("Health score", health["score"])
st.caption("The score is our own heuristic, not a standard. Penalties:")
st.json(health["penalties"])

tabs = st.tabs(["Overview", "Missing", "Duplicates", "Outliers",
                "Correlation", "Target", "Recommendations"])

with tabs[0]:
    st.write("Memory (bytes):", overview["memory_bytes"])
    st.write("Numerical:", overview["numerical_columns"])
    st.write("Categorical:", overview["categorical_columns"])
    st.json(overview["dtypes"])
    st.dataframe(df.head())

with tabs[1]:
    show_table(analyze_missing(df), "No missing values.")

with tabs[2]:
    duplicates = analyze_duplicates(df)
    st.write("Duplicate %:", duplicates["duplicate_percent"])
    st.dataframe(duplicates["records"])

with tabs[3]:
    outliers = analyze_outliers(df)
    show_table(outliers, "No columns could be checked.")
    if outliers:
        column = st.selectbox("Box plot column", [o["column"] for o in outliers])
        st.plotly_chart(px.box(df, y=column))

with tabs[4]:
    correlation = analyze_correlation(df)
    if len(correlation["matrix"]) >= 2:
        st.plotly_chart(px.imshow(correlation["matrix"], zmin=-1, zmax=1,
                                  color_continuous_scale="RdBu_r", text_auto=".2f"))
    show_table(correlation["high_pairs"], "No highly correlated pairs.")

target = None
with tabs[5]:
    choice = st.selectbox("Target column", df.columns, index=None)
    if choice:
        try:
            result = analyze_imbalance(df, choice)
            target = choice
            counts = result["class_counts"]
            st.plotly_chart(px.bar(x=[str(k) for k in counts], y=list(counts.values()),
                                   labels={"x": choice, "y": "Rows"}))
            st.write("Imbalance ratio:", result["imbalance_ratio"])
        except ValueError as error:
            st.warning(str(error))

with tabs[6]:
    show_table(generate_recommendations(df, target), "No recommendations.")