import pandas as pd
import pytest
from core.health_score import calculate_health_score


def test_clean_data_scores_100():
    df = pd.DataFrame({"a": range(10)})
    assert calculate_health_score(df)["score"] == 100


def test_missing_values_reduce_score():
    df = pd.DataFrame({"a": [1, 2, 3, None], "b": [1, 2, 3, 4]})
    result = calculate_health_score(df)

    assert result["penalties"]["missing"] == 16.67
    assert result["score"] == 83.3


def test_empty_dataset_is_rejected():
    with pytest.raises(ValueError):
        calculate_health_score(pd.DataFrame())