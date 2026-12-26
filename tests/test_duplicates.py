import pandas as pd
from core.duplicates import analyze_duplicates


def test_counts_extra_copies():
    df = pd.DataFrame({"a": [1, 1, 1, 2]})
    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 2
    assert result["duplicate_percent"] == 50.0
    assert len(result["records"]) == 3


def test_no_duplicates():
    result = analyze_duplicates(pd.DataFrame({"a": [1, 2]}))
    assert result["duplicate_count"] == 0


def test_empty_dataframe():
    result = analyze_duplicates(pd.DataFrame(columns=["a"]))
    assert result["duplicate_percent"] == 0.0