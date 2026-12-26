import pandas as pd
import pytest
from core.imbalance import analyze_imbalance


def test_detects_imbalance():
    df = pd.DataFrame({"y": ["no"] * 90 + ["yes"] * 10})
    result = analyze_imbalance(df, "y")

    assert result["imbalance_ratio"] == 9.0
    assert result["imbalanced"] is True


def test_balanced_classes():
    df = pd.DataFrame({"y": [0, 1] * 5})
    assert analyze_imbalance(df, "y")["imbalanced"] is False


def test_single_class_is_rejected():
    with pytest.raises(ValueError):
        analyze_imbalance(pd.DataFrame({"y": [1, 1]}), "y")