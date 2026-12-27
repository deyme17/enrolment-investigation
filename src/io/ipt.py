from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.validate.checks import assert_unique_key


def load_registrations(csv_path: Path | str) -> pd.DataFrame:
    """
    Load transcribed IPT report figures and derive the place-registration gap.
    The gap stays missing when the report gives no all-route places for a course.
    """
    df = pd.read_csv(csv_path, dtype="string")
    for col in ("places_total", "new_registrations"):
        df[col] = pd.to_numeric(df[col], errors="raise").astype("Int64")
    df["place_registration_gap"] = df["places_total"] - df["new_registrations"]
    assert_unique_key(df, ["academic_year", "inst_code", "programme_scope", "course_code"])
    order = [
        "academic_year",
        "inst_code",
        "programme_scope",
        "course_code",
        "reference_date",
        "places_total",
        "new_registrations",
        "place_registration_gap",
        "source_id",
    ]
    return df[order]


def load_curriculum(csv_path: Path | str) -> pd.DataFrame:
    """Load the transcribed study plans (one row per unit per plan version)."""
    df = pd.read_csv(csv_path, dtype={"uc_code": "string", "plan_version": "string"})
    for col in ("year", "semester", "uc_order"):
        df[col] = df[col].astype("Int64")
    df["ects"] = df["ects"].astype("float")
    df["is_optional"] = df["is_optional"].astype("bool")
    assert_unique_key(df, ["plan_version", "year", "semester", "uc_order", "uc_name"])
    return df
