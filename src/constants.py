from pathlib import Path

# === paths ===

PROCESSED_DIR = Path("data/processed")


# === processing ===

SUPPRESSION_THRESHOLD = 5
COMPRESSION_COUNT_COLS = ["first_preferences", "total_applications", "placements"]


# === source configuration ===

TARGET_INST_CODES = {"3243", "3053", "3118"}  # UPTomar/ESTA, IPCB, ISEL

TARGET_COURSES = {("3243", "L143"), ("3053", "L275"), ("3118", "L052")}

INFOCURSOS_SHEETS_SLUGS = [
    ("Formas Ingresso", "infocursos_entry_routes"),
    ("Situacao Apos 1 Ano", "infocursos_after_1y"),
]

INFOCURSOS_WORKBOOKS = ["Infocursos_2026.xlsx", "Infocursos_2025.xlsx"]

INFOCURSOS_COHORT_OVERRIDES = {
    ("Infocursos_2026.xlsx", "Situacao Apos 1 Ano", "2024/25_2023/24"): "2022/23-2023/24",
}

INFOCURSOS_HEADLINE_CATEGORIES = {
    "PercentagemOpcao1ConcursoNacional",
    "PercentagemOutrosRegimes",
    "PercentagemNaoEncontradosEnsinoSuperior",
}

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

INFOCURSOS_RENAME = {
    "Estabelecimento": "institution_name",
    "CodigoEstabelecimento": "institution_code",
    "UnidadeOrganica": "unit_name",
    "CodigoUnidadeOrganica": "unit_code",
    "NomeCurso": "course_name",
    "CodigoCurso": "course_code",
    "Grau": "degree_level",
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

CNA_OUTPUT_COLS = [
    *DGES_TEXT_COLS,
    "is_target",
    *DGES_INT_COLS,
    *DGES_FLOAT_COLS,
    "placement_to_place_ratio",
    "first_pref_to_place_ratio",
    "is_suppressed",
]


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
