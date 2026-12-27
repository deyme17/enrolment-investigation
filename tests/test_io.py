from pathlib import Path

import pandas as pd
import pytest
from src.io.dges_summary import load_dges_summary
from src.io.infocursos import load_infocursos_sheet
from src.io.ipt import load_curriculum, load_registrations

CSV = "data/raw/dges/dges_guide_L143_summary_transcribed.csv"
XLSX = "data/raw/infocursos/Infocursos_2025.xlsx"


def test_load_dges_summary_workspace():
    path = Path(CSV)
    if not path.exists():
        pytest.skip("Workspace DGES summary CSV not present")
    df = load_dges_summary(path)
    assert len(df) == 6
    assert df["inst_code"].dtype == "string"
    assert (df["inst_code"] == "3243").all()
    assert df["placement_to_place_ratio"].isna().sum() == 0


def test_load_dges_summary_rejects_invalid_numeric_values(tmp_path):
    path = tmp_path / "dges.csv"
    pd.DataFrame(
        {
            "academic_year": ["2025/26"],
            "inst_code": ["3243"],
            "course_code": ["L143"],
            "phase": [1],
            "places": ["invalid"],
        }
    ).to_csv(path, index=False)

    with pytest.raises(ValueError):
        load_dges_summary(path)


def test_load_dges_summary_rejects_placements_above_applications(tmp_path):
    path = tmp_path / "dges.csv"
    pd.DataFrame(
        {
            "academic_year": ["2025/26"],
            "inst_code": ["3243"],
            "course_code": ["L143"],
            "phase": [1],
            "places": [10],
            "placements": [15],
            "total_applications": [12],
            "first_preferences": [5],
        }
    ).to_csv(path, index=False)

    with pytest.raises(AssertionError, match="placements cannot exceed"):
        load_dges_summary(path)


def test_infocursos_blocks_numero_inscritos():
    with pytest.raises(ValueError, match="disallowed"):
        load_infocursos_sheet(XLSX, "Numero Inscritos")


def test_infocursos_filters_esta_licenciaturas():
    path = Path(XLSX)
    if not path.exists():
        pytest.skip(f"{XLSX} not present")
    df = load_infocursos_sheet(path, "Formas Ingresso", inst_codes={"3243"})
    assert len(df) > 0
    assert (df["course_code"] == "L143").any()


def test_infocursos_rejects_unsupported_sheet():
    with pytest.raises(ValueError, match="Unsupported"):
        load_infocursos_sheet(XLSX, "Unknown Sheet")


def test_load_registrations_calculates_gap(tmp_path):
    path = tmp_path / "registrations.csv"
    pd.DataFrame(
        {
            "academic_year": ["2025/26"],
            "inst_code": ["3243"],
            "programme_scope": ["L"],
            "course_code": ["L143"],
            "reference_date": ["2025-09-01"],
            "places_total": ["25"],
            "new_registrations": ["20"],
            "source_id": ["ipt-2025"],
        }
    ).to_csv(path, index=False)

    out = load_registrations(path)

    assert out.loc[0, "place_registration_gap"] == 5
    assert str(out["places_total"].dtype) == "Int64"
    assert str(out["new_registrations"].dtype) == "Int64"
    assert list(out.columns) == [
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


def test_load_registrations_preserves_missing_gap(tmp_path):
    path = tmp_path / "registrations.csv"
    pd.DataFrame(
        {
            "academic_year": ["2025/26"],
            "inst_code": ["3243"],
            "programme_scope": ["L"],
            "course_code": ["L143"],
            "reference_date": ["2025-09-01"],
            "places_total": [None],
            "new_registrations": ["20"],
            "source_id": ["ipt-2025"],
        }
    ).to_csv(path, index=False)

    out = load_registrations(path)

    assert pd.isna(out.loc[0, "place_registration_gap"])


def test_load_curriculum_converts_column_types(tmp_path):
    path = tmp_path / "curriculum.csv"
    pd.DataFrame(
        {
            "uc_code": ["UC001"],
            "plan_version": ["2025"],
            "year": ["1"],
            "semester": ["1"],
            "uc_order": ["1"],
            "uc_name": ["Mathematics"],
            "ects": ["6.0"],
            "is_optional": [False],
        }
    ).to_csv(path, index=False)

    out = load_curriculum(path)

    assert out["uc_code"].dtype == "string"
    assert out["plan_version"].dtype == "string"
    assert str(out["year"].dtype) == "Int64"
    assert str(out["semester"].dtype) == "Int64"
    assert str(out["uc_order"].dtype) == "Int64"
    assert out["ects"].dtype == "float64"
    assert out["is_optional"].dtype == "bool"


def test_load_curriculum_preserves_missing_integer_values(tmp_path):
    path = tmp_path / "curriculum.csv"
    pd.DataFrame(
        {
            "uc_code": ["UC001"],
            "plan_version": ["2025"],
            "year": [None],
            "semester": ["1"],
            "uc_order": ["1"],
            "uc_name": ["Mathematics"],
            "ects": ["6.0"],
            "is_optional": [False],
        }
    ).to_csv(path, index=False)

    out = load_curriculum(path)

    assert pd.isna(out.loc[0, "year"])
    assert str(out["year"].dtype) == "Int64"


def test_load_curriculum_rejects_duplicate_keys(tmp_path):
    path = tmp_path / "curriculum.csv"
    pd.DataFrame(
        {
            "uc_code": ["UC001", "UC002"],
            "plan_version": ["2025", "2025"],
            "year": ["1", "1"],
            "semester": ["1", "1"],
            "uc_order": ["1", "1"],
            "uc_name": ["Mathematics", "Mathematics"],
            "ects": ["6.0", "6.0"],
            "is_optional": [False, False],
        }
    ).to_csv(path, index=False)

    with pytest.raises(AssertionError):
        load_curriculum(path)
