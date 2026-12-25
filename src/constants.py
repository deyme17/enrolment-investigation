from pathlib import Path

PROCESSED_DIR = Path("data/processed")

COMPRESSION_COUNT_COLS = ["first_preferences", "total_applications", "placements"]
SUPPRESSION_THRESHOLD = 5

TARGET_INST_CODES = {"3243", "3053", "3118"}  # UPTomar/ESTA, IPCB, ISEL
INFOCURSOS_SHEETS_SLUGS = [
    ("Formas Ingresso", "infocursos_entry_routes"),
    ("Situacao Apos 1 Ano", "infocursos_after_1y"),
]

DGES_TEXT_COLS = [
    "academic_year",
    "inst_code",
    "inst_name",
    "course_code",
    "course_name",
    "cnaef_code",
]
DGES_INT_COLS = ["phase", "places", "first_preferences", "total_applications", "placements"]
DGES_FLOAT_COLS = ["last_placed_score"]

DISALLOWED_LICENCIATURA_SHEETS = {"Numero Inscritos"}
SUPPORTED_INFOCURSOS_SHEETS = {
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

SOURCE_TEXT_COLUMNS = [
    "source_id",
    "publisher",
    "title",
    "url",
    "retrieval_date",
    "observation_period",
    "file_or_table",
    "programme_scope",
    "notes_and_reuse",
]