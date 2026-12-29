from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd
import pytest
from src.io.dges_pdf import parse_dges_pdf


def mock_pdf_reader(text):
    return SimpleNamespace(pages=[SimpleNamespace(extract_text=lambda: text)])


def test_parse_dges_pdf_success(tmp_path):
    pdf_path = tmp_path / "ec25_f1_3243.pdf"

    text = """
    ACESSO AO ENSINO SUPERIOR 2025 1ª Fase
    Estabelecimento: 3243
    Curso Superior: 9001
    1ª 120 80
    Total 300 150
    Nota de candidatura 145.5
    Masc. 180 90
    Femin. 120 60
    """

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader(text),
    ):
        df = parse_dges_pdf(pdf_path)

    assert len(df) == 1

    row = df.iloc[0]

    assert row["source_file"] == pdf_path.name
    assert row["academic_year"] == "2025/26"
    assert row["phase"] == 1
    assert row["inst_code"] == "3243"
    assert row["course_code"] == "9001"

    assert row["candidates"] == 300
    assert row["placed"] == 150
    assert row["candidates_first_option"] == 120
    assert row["placed_first_option"] == 80

    assert row["candidates_male"] == 180
    assert row["placed_male"] == 90
    assert row["candidates_female"] == 120
    assert row["placed_female"] == 60

    assert row["mean_placed_score"] == 145.5


def test_parse_dges_pdf_missing_fields(tmp_path):
    pdf_path = tmp_path / "ec25_f1_3243.pdf"

    text = """
    ACESSO AO ENSINO SUPERIOR 2025 1ª Fase
    Estabelecimento: 3243
    """

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader(text),
    ):
        df = parse_dges_pdf(pdf_path)

    row = df.iloc[0]

    assert row["academic_year"] == "2025/26"
    assert row["phase"] == 1
    assert row["inst_code"] == "3243"

    assert pd.isna(row["course_code"])
    assert pd.isna(row["candidates"])
    assert pd.isna(row["placed"])
    assert pd.isna(row["mean_placed_score"])


def test_parse_dges_pdf_no_matches(tmp_path):
    pdf_path = tmp_path / "invalid.pdf"

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader("Unrelated PDF content"),
    ):
        df = parse_dges_pdf(pdf_path)

    row = df.iloc[0]

    assert pd.isna(row["academic_year"])
    assert row["phase"] == 1

    for col in [
        "inst_code",
        "course_code",
        "candidates",
        "placed",
        "mean_placed_score",
    ]:
        assert pd.isna(row[col])


def test_parse_dges_pdf_column_dtypes(tmp_path):
    pdf_path = tmp_path / "ec25_f1_3243.pdf"

    text = """
    ACESSO AO ENSINO SUPERIOR 2025 1ª Fase
    Estabelecimento: 3243
    Curso Superior: 9001
    Total 300 150
    Nota de candidatura 145.5
    """

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader(text),
    ):
        df = parse_dges_pdf(pdf_path)

    assert all(
        pd.api.types.is_string_dtype(df[col]) for col in ["academic_year", "inst_code", "course_code", "source_file"]
    )

    assert all(
        str(df[col].dtype) == "Int64"
        for col in [
            "phase",
            "candidates",
            "placed",
            "candidates_first_option",
            "placed_first_option",
            "candidates_male",
            "placed_male",
            "candidates_female",
            "placed_female",
        ]
    )

    assert str(df["mean_placed_score"].dtype) == "Float64"


def test_parse_dges_pdf_splits_merged_placed_and_pct(tmp_path):
    """Merged '4819' (48 placed, 19% of 250 candidates) must split to 48, not 4819."""
    pdf_path = tmp_path / "ec25_f1_3053.pdf"

    # pct = that group's CANDIDATES / all candidates
    # first option: 100 / 250 = 40% -> 48 placed -> "4840"
    # male:         150 / 250 = 60% ->  3 placed -> "360"  (small subgroup < 5)
    # female:       100 / 250 = 40% -> 57 placed -> "5740"
    text = """
    ACESSO AO ENSINO SUPERIOR 2025 1ª Fase
    Estabelecimento: 3053
    Curso Superior: L275
    1ª 100 4840
    Total 250 60
    Nota de candidatura 138.0
    Masc. 150 360
    Femin. 100 5740
    """

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader(text),
    ):
        df = parse_dges_pdf(pdf_path)

    row = df.iloc[0]
    assert row["candidates"] == 250
    assert row["placed"] == 60
    assert row["candidates_first_option"] == 100
    assert row["placed_first_option"] == 48
    assert row["candidates_male"] == 150
    assert row["placed_male"] == 3
    assert row["candidates_female"] == 100
    assert row["placed_female"] == 57


@pytest.mark.parametrize(
    ("merged", "candidates", "total", "expected"),
    [
        ("4819", 48, 250, 48),       # 48/250 = 19.2% -> 19
        ("31", 3, 250, 3),           # 3/250 = 1.2% -> 1 (escaped-suppression case)
        ("125", 12, 250, 12),        # 12/250 = 4.8% -> 5
        ("19", 19, 100, None),       # ambiguous: cannot tell placed=1, pct=9 vs unmerged
        ("4899", 48, 250, None),     # percentage mismatch
    ],
)
def test_split_placed_cases(merged, candidates, total, expected):
    from src.io.dges_pdf import _split_placed
    assert _split_placed(merged, candidates, total) == expected
