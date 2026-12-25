from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.validate.checks import assert_unique_key, safe_ratio

TEXT_COLS = ["academic_year", "inst_code", "inst_name", "course_code", "course_name", "cnaef_code"]
INT_COLS = ["phase", "places", "first_preferences", "total_applications", "placements"]
FLOAT_COLS = ["last_placed_score"]


def load_dges_summary(csv_path: Path | str) -> pd.DataFrame:
    """Load a transcribed DGES course-guide summary table with strict types and ratios."""
    path = Path(csv_path)
    df = pd.read_csv(path, dtype=str, keep_default_na=True)
    df.columns = [c.strip() for c in df.columns]

    for col in TEXT_COLS:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    for col in INT_COLS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="raise").astype("Int64")

    for col in FLOAT_COLS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="raise").astype("Float64")

    if "is_target" in df.columns:
        df["is_target"] = (
            df["is_target"].astype("string").str.strip().str.lower().map({"true": True, "false": False})
        )

    assert_unique_key(df, ["academic_year", "inst_code", "course_code", "phase"])

    df["placement_to_place_ratio"] = safe_ratio(
        df["placements"].astype("Float64"),
        df["places"].astype("Float64"),
    )
    df["first_pref_to_place_ratio"] = safe_ratio(
        df["first_preferences"].astype("Float64"),
        df["places"].astype("Float64"),
    )

    if (df["placements"] > df["total_applications"]).any():
        raise AssertionError("placements cannot exceed total_applications")
    if (df["first_preferences"] > df["total_applications"]).any():
        raise AssertionError("first_preferences cannot exceed total_applications")

    return df
