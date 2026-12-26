import pandas as pd
from core.outliers import analyze_outliers


def test_detects_outlier():
    df = pd.DataFrame({"a": [10, 12, 13, 14, 15, 16, 18, 100]})
    result = analyze_outliers(df)

    assert result[0]["outlier_count"] == 1
    assert result[0]["outlier_percent"] == 12.5


def test_skips_zero_iqr():
    assert analyze_outliers(pd.DataFrame({"a": [5] * 9 + [9]})) == []


def test_no_numerical_columns():
    assert analyze_outliers(pd.DataFrame({"city": ["Surat"]})) == []