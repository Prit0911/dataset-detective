import pandas as pd

from core.constant_columns import analyze_constant_columns
from core.duplicates import analyze_duplicates
from core.missing_values import analyze_missing
from core.outliers import analyze_outliers

RULES = {
    "missing": (40,30),
    "duplicates": (20,20),
    "constant_columns": (20, 50),
    "outliers": (20, 10),
}

def calculate_health_score(df: pd.DataFrame) -> dict:
    if df.empty:
        raise ValueError("Cannot score an empty dataset")

    missing_cells = sum(item["missing_count"] for item in analyze_missing(df))
    outliers = analyze_outliers(df)

    rates = {
        "missing": missing_cells / df.size * 100,
        "duplicates": analyze_duplicates(df)["duplicate_percent"],
        "constant_columns": len(analyze_constant_columns(df)) / len(df.columns) * 100,
        "outliers": (
            sum(item["outlier_percent"] for item in outliers) / len(outliers)
            if outliers else 0.0
        ),
    }

    penalties = {
        name: round(weight * min(rates[name] / worst, 1), 2)
        for name, (weight, worst) in RULES.items()
    }

    return {
        "score": round(100 - sum(penalties.values()), 1),
        "penalties": penalties,
    }