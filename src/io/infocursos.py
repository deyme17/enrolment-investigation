from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.constants import (
    DISALLOWED_LICENCIATURA_SHEETS,
    INFOCURSOS_COHORT_OVERRIDES,
    INFOCURSOS_RENAME,
    SUPPORTED_INFOCURSOS_SHEETS,
)
from src.validate.checks import assert_unique_key


def load_infocursos_sheet(
    xlsx_path: Path | str,
    sheet_name: str,
    inst_codes: set[str] | None = None,
    study_level_filter: str | None = "Licenciatura 1.º ciclo",
) -> pd.DataFrame:
    """Load an InfoCursos sheet with its own headers, keeping codes as text."""
    if sheet_name in DISALLOWED_LICENCIATURA_SHEETS:
        raise ValueError(
            f"Sheet {sheet_name!r} is disallowed for licenciatura intake analysis per PROBLEM.md §5."
        )
    if sheet_name not in SUPPORTED_INFOCURSOS_SHEETS:
        raise ValueError(f"Unsupported InfoCursos sheet: {sheet_name!r}")

    path = Path(xlsx_path)
    raw = pd.read_excel(path, sheet_name=sheet_name, header=None, dtype=str)

    # locate Estabelecimento header
    header_rows = raw.index[raw.iloc[:, 0].fillna("").str.strip() == "Estabelecimento"]
    if len(header_rows) == 0:
        raise ValueError(f"Could not locate the header row in {path.name} [{sheet_name}]")

    hdr = int(header_rows[0])
    df = raw.iloc[hdr + 1 :].copy().reset_index(drop=True)
    df.columns = raw.iloc[hdr].fillna("").str.strip().tolist()
    df = df.rename(columns=INFOCURSOS_RENAME)

    # clean up & filter
    for col in ("institution_code", "unit_code", "course_code"):
        df[col] = df[col].astype("string").str.strip()
    if study_level_filter:
        df = df[df["degree_level"].astype("string").str.strip() == study_level_filter].copy()
    if inst_codes:
        df = df[df["unit_code"].isin(inst_codes)].copy()

    df["source_file"] = path.name
    df["sheet_name"] = sheet_name
    assert_unique_key(df, ["source_file", "unit_code", "course_code"])
    return df


def _cohort_window(file_name: str, sheet_name: str, raw_value: str) -> str:
    """Normalize cohort years, applying documented source-specific overrides."""
    key = (file_name, sheet_name, raw_value)
    if key in INFOCURSOS_COHORT_OVERRIDES:
        return INFOCURSOS_COHORT_OVERRIDES[key]

    if any(k[:2] == key[:2] for k in INFOCURSOS_COHORT_OVERRIDES):
        raise ValueError(
            f"Unreviewed cohort value {raw_value!r} in {file_name} [{sheet_name}]"
        )
    return "-".join(sorted(raw_value.split("_")))


def to_indicator_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Reshape a loaded sheet to one row per course, indicator, cohort window and category."""
    count_col = next(c for c in df.columns if c.startswith("NumeroInscritos"))
    years_col = next(c for c in df.columns if c.startswith("AnosInscritos"))
    share_cols = [c for c in df.columns if c.startswith("Percentagem")]

    wide = df.assign(
        inst_code=df["unit_code"],
        indicator_name=df["sheet_name"],
        cohort_window=[
            _cohort_window(f, s, y)
            for f, s, y in zip(df["source_file"], df["sheet_name"], df[years_col])
        ],
        cohort_n=pd.to_numeric(df[count_col], errors="raise"), # so that small counts can be suppressed afterwards
    )
    long = wide.melt(
        id_vars=["inst_code", "course_code", "indicator_name", "cohort_window", "cohort_n"],
        value_vars=share_cols,
        var_name="category",
        value_name="share_pct",
    )
    long["share_pct"] = pd.to_numeric(long["share_pct"], errors="coerce")
    return long
