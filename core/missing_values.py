import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype

def analyze_missing(df: pd.DataFrame, threshold: float = 50.0) -> list[dict]:
    report = []

    for column, count in df.isna().sum().items():
        if count == 0:
            continue

        percent = count / len(df) * 100
        series = df[column]

        if percent > threshold:
            suggestion = "Consider dropping this column, if it isn't important"
        elif is_numeric_dtype(series) and not is_bool_dtype(series):
            suggestion = "Consider filling with the median"
        else:
            suggestion = "Consider filling with the mode or 'Unknown'"

        report.append({
            "column": column, 
            "missing_count": int(count),
            "missing_percent": round(float(percent), 2),
            "excessive": bool(percent > threshold),
            "suggestion": suggestion,
        })
    return report