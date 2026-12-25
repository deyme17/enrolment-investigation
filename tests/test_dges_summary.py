from pathlib import Path

import pandas as pd
import pytest
from src.validate.checks import assert_unique_key

CSV = Path("data/raw/dges/dges_guide_L143_summary_transcribed.csv")


@pytest.fixture
def summary() -> pd.DataFrame:
    return pd.read_csv(CSV)


def test_one_row_per_year_and_phase(summary):
    assert_unique_key(summary, ["year", "phase"])
    assert len(summary) == 6


def test_internal_consistency(summary):
    assert (summary["placed"] <= summary["candidates"]).all()
    assert (summary["candidates_first_option"] <= summary["candidates"]).all()
    assert (summary["placed_first_option"] <= summary["placed"]).all()
    both = summary.dropna(subset=["candidates_female", "candidates_male"])
    assert (
        both["candidates_female"] + both["candidates_male"] == both["candidates"]
    ).all()
    placed_both = summary.dropna(subset=["placed_female", "placed_male"])
    assert (
        placed_both["placed_female"] + placed_both["placed_male"]
        == placed_both["placed"]
    ).all()


@pytest.mark.parametrize(
    ("year", "candidates", "first", "placed", "grade"),
    [(2023, 13, 3, 4, 149.0), (2024, 8, 4, 4, 132.3)],
)
def test_matches_phase_1_pdfs(summary, year, candidates, first, placed, grade):
    row = summary[(summary["year"] == year) & (summary["phase"] == 1)].iloc[0]
    assert row["candidates"] == candidates
    assert row["candidates_first_option"] == first
    assert row["placed"] == placed
    # The 2024 page shows 132.4 and the PDF 132.3: rounding differs between sources.
    assert row["mean_application_grade"] == pytest.approx(grade, abs=0.11)
