import pandas as pd
from core.recommendations import generate_recommendations


def test_clean_data_has_no_recommendations():
    assert generate_recommendations(pd.DataFrame({"a": range(10)})) == []


def test_reports_missing_values():
    recs = generate_recommendations(pd.DataFrame({"a": [1, 2, 3, None]}))
    assert "missing" in recs[0]["issue"]


def test_reports_imbalanced_target():
    df = pd.DataFrame({"y": ["no"] * 90 + ["yes"] * 10})
    recs = generate_recommendations(df, target="y")

    assert any("imbalanced" in r["issue"] for r in recs)