from pathlib import Path


# === paths ===

PROCESSED_DIR = Path("data/processed")


# === processing ===

SUPPRESSION_THRESHOLD = 5
COMPRESSION_COUNT_COLS = ["first_preferences", "total_applications", "placements"]


# === source configuration ===

TARGET_INST_CODES = {"3243", "3053", "3118"}  # UPTomar/ESTA, IPCB, ISEL

INFOCURSOS_SHEETS_SLUGS = [
    ("Formas Ingresso", "infocursos_entry_routes"),
    ("Situacao Apos 1 Ano", "infocursos_after_1y"),
]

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


# === source registry schema ===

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


# === DGES schema ===

DGES_TEXT_COLS = [
    "academic_year",
    "inst_code",
    "inst_name",
    "course_code",
    "course_name",
    "cnaef_code",
]

DGES_INT_COLS = [
    "phase",
    "places",
    "first_preferences",
    "total_applications",
    "placements",
]

DGES_FLOAT_COLS = ["last_placed_score"]


# === processed data schema ===

PROCESSED_TEXT_COLS = [
    "academic_year",
    "inst_code",
    "course_code",
    "source_file",
]

PROCESSED_INT_COLS = [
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

PROCESSED_FLOAT_COLS = ["mean_placed_score"]

PROCESSED_UNIQUE_KEY = [
    "academic_year",
    "phase",
    "inst_code",
    "course_code",
]


# === regex patterns ===

YEAR_PATTERN = r"ACESSO AO ENSINO SUPERIOR\s+(\d{4})\s+(\d)ª\s+Fase"
INSTITUTION_PATTERN = r"Estabelecimento:\s*([0-9A-Za-z]+)"
COURSE_PATTERN = r"Curso Superior:\s*([0-9A-Za-z]+)"

FIRST_PREFERENCE_PATTERN = r"1ª\s+(\d+)\s+(\d+)"
TOTAL_PATTERN = r"Total\s+(\d+)\s+(\d+)"

MEAN_GRADE_PATTERN = r"Nota de candidatura\s+([0-9]+(?:\.[0-9]+)?)"

MALE_PATTERN = r"Masc\.\s+(\d+)\s+(\d+)"
FEMALE_PATTERN = r"Femin\.\s+(\d+)\s+(\d+)"
