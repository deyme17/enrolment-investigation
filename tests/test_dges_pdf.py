
from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd
import pytest

from src.io.dges_pdf import parse_dges_phase1_pdf


def mock_pdf_reader(text):
    return SimpleNamespace(
        pages=[SimpleNamespace(extract_text=lambda: text)]
    )


def test_parse_dges_phase1_pdf_success(tmp_path):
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
        df = parse_dges_phase1_pdf(pdf_path)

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


def test_parse_dges_phase1_pdf_missing_fields(tmp_path):
    pdf_path = tmp_path / "ec25_f1_3243.pdf"

    text = """
    ACESSO AO ENSINO SUPERIOR 2025 1ª Fase
    Estabelecimento: 3243
    """

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader(text),
    ):
        df = parse_dges_phase1_pdf(pdf_path)

    row = df.iloc[0]

    assert row["academic_year"] == "2025/26"
    assert row["phase"] == 1
    assert row["inst_code"] == "3243"

    assert pd.isna(row["course_code"])
    assert pd.isna(row["candidates"])
    assert pd.isna(row["placed"])
    assert pd.isna(row["mean_placed_score"])


def test_parse_dges_phase1_pdf_no_matches(tmp_path):
    pdf_path = tmp_path / "invalid.pdf"

    with patch(
        "src.io.dges_pdf.PdfReader",
        return_value=mock_pdf_reader("Unrelated PDF content"),
    ):
        df = parse_dges_phase1_pdf(pdf_path)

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


def test_parse_dges_phase1_pdf_column_dtypes(tmp_path):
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
        df = parse_dges_phase1_pdf(pdf_path)

    assert all(
        pd.api.types.is_string_dtype(df[col])
        for col in ["academic_year", "inst_code", "course_code", "source_file"]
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
