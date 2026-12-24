from __future__ import annotations

from pathlib import Path
import pandas as pd

from src.validate.checks import assert_unique_key

DISALLOWED_LICENCIATURA_SHEETS = {"Numero Inscritos"}

SUPPORTED_SHEETS = {
    "Formas Ingresso",
    "Percentil Entrada",
    "Situacao Apos 1 Ano",
    "Classificacoes Finais",
    "Inscritos por Sexo",
    "Inscritos por Nacionalidade",
    "Inscritos por Idade",
    "Desemprego Registado",
    "Taxa de Conclusao",
}


def load_infocursos_sheet(
    xlsx_path: Path | str,
    sheet_name: str,
    inst_codes: set[str] | None = None,
    study_level_filter: str | None = "Licenciatura 1.º ciclo",
) -> pd.DataFrame:
    """Load an InfoCursos workbook sheet, preserving codes as text and enforcing scope rules."""
    if sheet_name in DISALLOWED_LICENCIATURA_SHEETS:
        raise ValueError(
            f"Sheet {sheet_name!r} is disallowed for licenciatura intake analysis per PROBLEM.md §5."
        )
    if sheet_name not in SUPPORTED_SHEETS:
        raise ValueError(f"Unsupported InfoCursos sheet: {sheet_name!r}")

    path = Path(xlsx_path)
    raw = pd.read_excel(path, sheet_name=sheet_name, header=None, dtype=str)

    # InfoCursos sheets has header rows before the table.
    header_idx = raw.index[raw.iloc[:, 0].fillna("").str.contains("Instituição", case=False, na=False)]
    
    if len(header_idx) == 0:
        # locate the first row where column 3 matches a 4-digit organic-unit code.
        code_rows = raw.index[raw.iloc[:, 3].fillna("").str.fullmatch(r"\d{4}")]
        if len(code_rows) == 0:
            raise ValueError(f"Could not locate table rows in {path.name} [{sheet_name}]")
        
        start_row = int(code_rows[0])
        df = raw.iloc[start_row:].copy().reset_index(drop=True)
        base_cols = [
            "inst_name",
            "inst_code",
            "unit_name",
            "unit_code",
            "subsystem_owner",
            "subsystem_type",
            "course_name",
            "course_code",
            "degree_level",
        ]
        extra_cols = [f"metric_{i}" for i in range(df.shape[1] - len(base_cols))]
        df.columns = base_cols + extra_cols
    else:
        hdr = int(header_idx[0])
        headers = raw.iloc[hdr].fillna("").str.strip().tolist()
        df = raw.iloc[hdr + 1 :].copy().reset_index(drop=True)
        df.columns = headers

    for col in ("inst_code", "unit_code", "course_code"):
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    if study_level_filter and "degree_level" in df.columns:
        df = df[df["degree_level"].astype("string").str.strip() == study_level_filter].copy()

    if inst_codes and "unit_code" in df.columns:
        df = df[df["unit_code"].isin(inst_codes)].copy()

    df["source_file"] = path.name
    df["sheet_name"] = sheet_name

    key = [c for c in ("source_file", "unit_code", "course_code") if c in df.columns]
    if key:
        assert_unique_key(df, key)

    return df
