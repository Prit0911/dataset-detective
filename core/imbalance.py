import pandas as pd

def analyze_imbalance(df: pd.DataFrame, target: str, threshold: float = 3.0) -> dict:
    if target not in df.columns:
        raise ValueError(f"Colmn '{target}' was not found")

    counts = df[target].value_counts()
    counts = counts[counts > 0]

    if len(counts) < 2:
        raise ValueError("The target needs at least two classes")
    if len(counts) > 20:
        raise ValueError("Too many distinct values for a class column")

    ratio = float(counts.max() / counts.min())
    percents = (counts / counts.sum() * 100).round(2)

    return {
        "class_counts": counts.to_dict(),
        "class_percents": percents.to_dict(),
        "imbalance_ratio": round(ratio, 2),
        "imbalanced": ratio > threshold,
    }