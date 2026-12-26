import pandas as pd
from core.constant_columns import analyze_constant_columns


def test_detects_constant_and_near_constant():
    df = pd.DataFrame({
        "constant": [1] * 20,
        "near": [0] * 19 + [1],
        "varied": list(range(20)),
    })
    result = analyze_constant_columns(df)

    assert [item["type"] for item in result] == ["constant", "near-constant"]


def test_all_missing_is_constant():
    result = analyze_constant_columns(pd.DataFrame({"a": [None, None]}))
    assert result[0]["type"] == "constant"


def test_empty_dataframe():
    assert analyze_constant_columns(pd.DataFrame(columns=["a"])) == []