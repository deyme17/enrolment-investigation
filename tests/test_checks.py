import pandas as pd
import pytest

from src.validate.checks import assert_total, assert_unique_key, safe_ratio


def test_unique_key_passes_and_fails():
    ok = pd.DataFrame({"year": [2023, 2024], "phase": [1, 1]})
    assert_unique_key(ok, ["year", "phase"])
    bad = pd.DataFrame({"year": [2023, 2023], "phase": [1, 1]})
    with pytest.raises(AssertionError):
        assert_unique_key(bad, ["year", "phase"])


def test_total_matches_control():
    df = pd.DataFrame({"places": [10, 20]})
    assert_total(df, "places", 30)
    with pytest.raises(AssertionError):
        assert_total(df, "places", 31)


def test_safe_ratio_does_not_divide_by_zero():
    result = safe_ratio(pd.Series([1, 2]), pd.Series([0, 4]))
    assert pd.isna(result.iloc[0])
    assert result.iloc[1] == 0.5
