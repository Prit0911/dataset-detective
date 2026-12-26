import pandas as pd

from core.constant_columns import analyze_constant_columns
from core.correlation import analyze_correlation
from core.duplicates import analyze_duplicates
from core.imbalance import analyze_imbalance
from core.missing_values import analyze_missing
from core.outliers import analyze_outliers


def _item(issue: str, action: str, reason: str) -> dict:
    return {"issue": issue, "action": action, "reason": reason}


def generate_recommendations(df: pd.DataFrame, target: str | None = None) -> list[dict]:
    recs = []

    for m in analyze_missing(df):
        recs.append(_item(
            f"'{m['column']}' is {m['missing_percent']}% missing",
            m["suggestion"],
            "Missing values can bias results and break some models.",
        ))

    duplicates = analyze_duplicates(df)["duplicate_count"]
    if duplicates:
        recs.append(_item(
            f"{duplicates} duplicate rows",
            "Check whether they are real repeats before removing them.",
            "Accidental copies give some records extra weight.",
        ))

    for c in analyze_constant_columns(df):
        recs.append(_item(
            f"'{c['column']}' is {c['type']}",
            "Review whether this column is needed.",
            "It carries little information.",
        ))

    for o in analyze_outliers(df):
        if o["outlier_count"]:
            recs.append(_item(
                f"'{o['column']}' has {o['outlier_count']} outliers",
                "Verify these values before changing them.",
                "Extreme values can distort averages and models.",
            ))

    for pair in analyze_correlation(df)["high_pairs"]:
        first, second = pair["columns"]
        recs.append(_item(
            f"'{first}' and '{second}' are highly correlated",
            "Consider keeping only one for linear models.",
            "They may carry overlapping information.",
        ))

    if target and analyze_imbalance(df, target)["imbalanced"]:
        recs.append(_item(
            f"Target '{target}' is imbalanced",
            "Use precision and recall, and consider class weights.",
            "Accuracy alone can hide poor results on rare classes.",
        ))

    return recs