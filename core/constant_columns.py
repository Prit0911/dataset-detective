import pandas as pd

def analyze_constant_columns(df: pd.DataFrame, threshold: float = 0.95) -> list[dict]:
    if df.empty:
        return []

    report = []
    for column in df.columns:
        shares = df[column].value_counts(normalize=True, dropna=False)
        top_share = float(shares.iloc[0])

        if top_share < threshold:
            continue

        report.append({
            "column": column,
            "type": "constant" if len(shares) == 1 else "near-constant",
            "top_value_percent": round(top_share * 100, 2),
        })

    return report