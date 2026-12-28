import pandas as pd
import pytest
from src.transform.metrics import (
    compute_cna_phase_metrics,
    compute_one_year_not_enrolled_share,
    compute_route_shares,
)
from src.transform.supression import apply_small_cell_suppression


def test_small_cell_suppression_preserves_zero_and_masks_1_to_4():
    df = pd.DataFrame({"placements": [0, 1, 4, 5, 12]})
    out = apply_small_cell_suppression(df, ["placements"])
    assert out["placements"].iloc[0] == 0
    assert pd.isna(out["placements"].iloc[1])
    assert pd.isna(out["placements"].iloc[2])
    assert out["placements"].iloc[3] == 5
    assert out["placements"].iloc[4] == 12
    assert out["is_suppressed"].tolist() == [False, True, True, False, False]


def test_compute_cna_phase_metrics_keeps_phases_separate():
    df = pd.DataFrame(
        {
            "academic_year": ["2023/24", "2023/24"],
            "phase": [1, 2],
            "places": [25, 21],
            "first_preferences": [3, 0],
            "total_applications": [13, 5],
            "placements": [4, 0],
        }
    )
    out = compute_cna_phase_metrics(df)
    assert out["placement_to_place_ratio"].iloc[0] == pytest.approx(0.16)
    assert out["first_pref_to_place_ratio"].iloc[0] == pytest.approx(0.12)
    assert out["unfilled_places"].tolist() == [21, 21]


def test_compute_route_shares_handles_zero_total():
    df = pd.DataFrame({"cna": [10, 0], "other": [5, 0], "total": [15, 0]})
    out = compute_route_shares(df, ["cna", "other"], "total")
    assert out["cna_share"].iloc[0] == pytest.approx(10 / 15)
    assert pd.isna(out["cna_share"].iloc[1])


def test_compute_one_year_not_enrolled_share():
    df = pd.DataFrame({"not_enrolled": [3, 0], "cohort_n": [20, 0]})
    out = compute_one_year_not_enrolled_share(df, "not_enrolled", "cohort_n")
    assert out["not_enrolled_national_he_1y_share"].iloc[0] == pytest.approx(0.15)
    assert pd.isna(out["not_enrolled_national_he_1y_share"].iloc[1])
