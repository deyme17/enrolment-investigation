from pathlib import Path

import pytest
from src.io.dges_summary import load_dges_summary
from src.io.infocursos import load_infocursos_sheet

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
