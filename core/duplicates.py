import pandas as pd

def analyze_duplicates(df: pd.DataFrame) -> dict:
    count = int(df.duplicated().sum())
    percent = count / len(df) * 100 if len(df) else 0.0

    return {
        "duplicate_count": count,
        "duplicate_percent": round(float(percent), 2),
        "records": df[df.duplicated(keep=False)],
    }