import pandas as pd
from core.profiling import get_overview

def test_solits_columns_type():
    df = pd.DataFrame({
        "age": [29],
        "city": ['surat'],
        "active": [True],
    })
    result = get_overview(df)

    assert result["numerical_columns"] == ["age"]
    assert result["categorical_columns"] == ["city", "active"]

def test_no_rows():
    result = get_overview(pd.DataFrame(columns=["a", "b"]))

    assert result["rows"] == 0
    assert result["columns"] == 2

def test_every_column_is_classified():
    df = pd.DataFrame({"age": [20], "city": ['surat'], "active": [True]})
    result = get_overview(df)

    classified = result["numerical_columns"] + result["categorical_columns"]

    assert sorted(classified) == sorted(df.columns)