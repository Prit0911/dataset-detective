import pandas as pd
from core.correlation import analyze_correlation


def test_finds_correlated_pair():
    df = pd.DataFrame({"a": [1, 2, 3, 4], "b": [2, 4, 6, 8], "c": [1, -1, -1, 1]})
    result = analyze_correlation(df)

    assert [p["columns"] for p in result["high_pairs"]] == [("a", "b")]


def test_finds_negative_correlation():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [3, 2, 1]})
    assert analyze_correlation(df)["high_pairs"][0]["correlation"] == -1.0


def test_no_numerical_columns():
    df = pd.DataFrame({"city": ["Surat"]})
    assert analyze_correlation(df)["high_pairs"] == []