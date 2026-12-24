import pandas as pd


def assert_unique_key(df: pd.DataFrame, key: list[str]) -> None:
    """Fail if the key columns do not identify each row exactly once."""
    duplicated = df.duplicated(subset=key, keep=False)
    if duplicated.any():
        raise AssertionError(f"{int(duplicated.sum())} rows share a key: {key}")


def assert_total(df: pd.DataFrame, column: str, expected: float) -> None:
    """Fail if a column does not add up to the control total from the source."""
    actual = df[column].sum()
    if actual != expected:
        raise AssertionError(f"{column}: got {actual}, expected {expected}")


def safe_ratio(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    """Divide, returning NA (not 0 or inf) where the denominator is 0 or missing."""
    denominator = denominator.where(denominator != 0)
    return numerator / denominator
