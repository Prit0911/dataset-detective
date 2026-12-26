# Dataset Detective

A Streamlit app that inspects CSV files for data quality issues.

## Problem
Problems such as missing values and duplicates can silently distort
analysis and machine learning models.

## Features
- Dataset overview
- Missing value and duplicate detection
- Constant and near-constant column detection
- IQR outlier detection with box plots
- Class distribution and imbalance check
- Pearson correlation heatmap
- Heuristic health score (0-100) and rule-based recommendations

## Tech stack
Python, Pandas, Streamlit, Plotly, Pytest

## Architecture
`core/` holds the analysis logic and has no UI code. `app.py` displays it.

## Setup
    python -m venv venv
    venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
    pip install -r requirements.txt
    streamlit run app.py

## Testing
    python -m pytest

## Limitations
- The health score weights are our own, not a standard.
- Only UTF-8, comma-separated files are supported.
- The whole file is loaded into memory.
- Outliers are skipped for columns where the IQR is 0.

## Future improvements
Dataset comparison, PDF reports, large file handling.