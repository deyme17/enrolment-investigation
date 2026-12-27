import pandas as pd
import pytest
from src.io.infocursos import _cohort_window, to_indicator_rows


def test_cohort_window_sorts_years():
    result = _cohort_window(
        "Infocursos_2025.xlsx",
        "Formas Ingresso",
        "2024/25_2023/24",
    )
    assert result == "2023/24-2024/25"


def test_cohort_window_applies_override():
    result = _cohort_window(
        "Infocursos_2026.xlsx",
        "Situacao Apos 1 Ano",
        "2024/25_2023/24",
    )
    assert result == "2022/23-2023/24"


def test_cohort_window_rejects_unreviewed_value():
    with pytest.raises(ValueError, match="Unreviewed cohort value"):
        _cohort_window(
            "Infocursos_2026.xlsx",
            "Situacao Apos 1 Ano",
            "2025/26_2024/25",
        )


@pytest.fixture
def indicator_df():
    return pd.DataFrame(
        {
            "unit_code": ["3243"],
            "course_code": ["L143"],
            "sheet_name": ["Formas Ingresso"],
            "source_file": ["Infocursos_2025.xlsx"],
            "AnosInscritos": ["2024/25_2023/24"],
            "NumeroInscritos": [40],
            "PercentagemConcursoNacional": [75],
            "PercentagemOutrosRegimes": [25],
        }
    )


def test_to_indicator_rows_reshapes_wide_to_long(indicator_df):
    result = to_indicator_rows(indicator_df)
    assert len(result) == 2
    assert result["category"].tolist() == [
        "PercentagemConcursoNacional",
        "PercentagemOutrosRegimes",
    ]


def test_to_indicator_rows_preserves_metadata(indicator_df):
    result = to_indicator_rows(indicator_df)
    assert result["inst_code"].eq("3243").all()
    assert result["course_code"].eq("L143").all()
    assert result["indicator_name"].eq("Formas Ingresso").all()
    assert result["cohort_window"].eq("2023/24-2024/25").all()
    assert result["cohort_n"].eq(40).all()


def test_to_indicator_rows_converts_shares_to_numeric(indicator_df):
    result = to_indicator_rows(indicator_df)
    assert pd.api.types.is_numeric_dtype(result["share_pct"])
    assert result["share_pct"].tolist() == [75, 25]


def test_to_indicator_rows_rejects_invalid_cohort_count(indicator_df):
    indicator_df["NumeroInscritos"] = ["invalid"]
    with pytest.raises(ValueError):
        to_indicator_rows(indicator_df)
