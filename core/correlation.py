from itertools import combinations
import pandas as pd

def analyze_correlation(df: pd.DataFrame, threshold: float = 0.8) -> dict:
    matrix = df.select_dtypes(include="number").corr()
    pairs = []

    for first, second in combinations(matrix.columns, 2):
        value = matrix.loc[first, second]

        if abs(value) >= threshold:
            pairs.append({
                "columns": (first, second),
                "correlation": round(float(value), 3),
            })
    return {"matrix": matrix, "high_pairs": pairs}