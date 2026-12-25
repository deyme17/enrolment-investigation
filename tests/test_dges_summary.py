from pathlib import Path

import pandas as pd
import pytest

from src.validate.checks import assert_unique_key

CSV = Path("data/raw/dges/dges_guide_L143_summary_transcribed.csv")


@pytest.fixture
def summary() -> pd.DataFrame:
    return pd.read_csv(CSV, dtype={"academic_year": "string", "inst_code": "string", "course_code": "string"})


def test_one_row_per_year_and_phase(summary):
    assert_unique_key(summary, ["academic_year", "inst_code", "course_code", "phase"])
    assert len(summary) == 6


def test_internal_consistency(summary):
    assert (summary["placements"] <= summary["places"]).all()
    assert (summary["placements"] <= summary["total_applications"]).all()
    assert (summary["first_preferences"] <= summary["total_applications"]).all()


@pytest.mark.parametrize(
    ("academic_year", "first_preferences", "total_applications", "placements", "last_placed_score"),
    [
        ("2023/24", 3, 13, 4, 175.1),
        ("2024/25", 4, 8, 4, 126.6),
    ],
)
def test_matches_phase_1_pdfs(
    summary, academic_year, first_preferences, total_applications, placements, last_placed_score
):
    row = summary[(summary["academic_year"] == academic_year) & (summary["phase"] == 1)].iloc[0]
    assert row["first_preferences"] == first_preferences
    assert row["total_applications"] == total_applications
    assert row["placements"] == placements
    assert row["last_placed_score"] == pytest.approx(last_placed_score, abs=0.05)
