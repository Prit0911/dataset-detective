import pandas as pd

def analyze_outliers(df: pd.DataFrame) -> list[dict]:
    report = []

    for column in df.select_dtypes(include="number").columns:
        values = df[column].dropna()
        if values.empty:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1
        if iqr == 0:
            continue

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        outliers = values[(values < lower) | (values > upper)]

        report.append({
            "column": column,
            "lower_bound": lower,
            "upper_bound": upper,
            "outlier_count": len(outliers),
            "outlier_percent": round(len(outliers) / len(values) * 100, 2),
        })
    return report