import pandas as pd
from src.transform.metrics import compute_cna_phase_metrics
from src.transform.supression import suppress_cna_admissions, suppress_shares


def test_course_totals_stay_but_small_group_score_is_hidden():
    df = pd.DataFrame(
        {
            "places": [25],
            "first_preferences": [3],
            "total_applications": [13],
            "placements": [4],
            "last_placed_score": [175.1],
        }
    )
    out = compute_cna_phase_metrics(suppress_cna_admissions(df)).iloc[0]
    assert out["first_preferences"] == 3
    assert out["placements"] == 4
    assert out["placement_to_place_ratio"] == 0.16
    assert pd.isna(out["last_placed_score"])
    assert out["is_suppressed"]


def test_small_shares_cannot_be_recovered_from_the_rest():
    df = pd.DataFrame(
        {
            "inst_code": "3243",
            "course_code": "L143",
            "indicator_name": "Formas Ingresso",
            "cohort_window": "2023/24–2024/25",
            "cohort_n": 47,
            "category": ["a", "b", "c", "d"],
            "share_pct": [19.1, 2.1, 2.1, 76.7],
        }
    )
    out = suppress_shares(df)
    hidden = out[out["is_suppressed"]]
    assert set(hidden["category"]) == {"a", "b", "c"}
    assert hidden["share_pct"].isna().all()


def test_headline_share_is_kept_when_another_cell_can_protect():
    df = pd.DataFrame(
        {
            "inst_code": "3243",
            "course_code": "L143",
            "indicator_name": "Situacao Apos 1 Ano",
            "cohort_window": "2022/23–2023/24",
            "cohort_n": 37,
            "category": ["stayed", "moved", "PercentagemNaoEncontradosEnsinoSuperior"],
            "share_pct": [56.8, 2.7, 40.5],
        }
    )
    out = suppress_shares(df)
    assert set(out[out["is_suppressed"]]["category"]) == {"stayed", "moved"}


def test_all_shares_are_hidden_when_cohort_is_too_small():
    df = pd.DataFrame(
        {
            "inst_code": "3243",
            "course_code": "L143",
            "indicator_name": "Formas Ingresso",
            "cohort_window": "2023/24–2024/25",
            "cohort_n": 4,
            "category": ["a", "b"],
            "share_pct": [75, 25],
        }
    )

    out = suppress_shares(df)
    assert out["is_suppressed"].all()
    assert out["share_pct"].isna().all()
    assert "cohort_n" not in out.columns


def test_large_shares_remain_visible():
    df = pd.DataFrame(
        {
            "inst_code": "3243",
            "course_code": "L143",
            "indicator_name": "Formas Ingresso",
            "cohort_window": "2023/24–2024/25",
            "cohort_n": 100,
            "category": ["a", "b"],
            "share_pct": [60, 40],
        }
    )

    out = suppress_shares(df)

    assert not out["is_suppressed"].any()
    assert out["share_pct"].notna().all()
