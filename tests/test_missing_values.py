import pandas as pd
from core.missing_values import analyze_missing


def test_reports_missing_percent():
    df = pd.DataFrame({"a": [1, None, 3, 4], "b": [1, 2, 3, 4]})
    report = analyze_missing(df)

    assert len(report) == 1
    assert report[0]["missing_percent"] == 25.0
    assert report[0]["excessive"] is False


def test_all_missing_column_is_excessive():
    report = analyze_missing(pd.DataFrame({"a": [None, None]}))
    assert report[0]["excessive"] is True


def test_empty_dataframe():
    assert analyze_missing(pd.DataFrame(columns=["a"])) == []