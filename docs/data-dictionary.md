# Data Dictionary (`data/processed/`)

Definitions, data types, allowed values, and missing-value conventions for all processed datasets in `enrolment-investigation`.

---

## Global Conventions

- **Identifiers & Codes:** Institution (`inst_code`), organic unit (`unit_code`), and course (`course_code`) codes are stored strictly as **string/text** (`string`) to preserve leading zeros and alphanumeric formatting (e.g., `"3243"`, `"L143"`).
- **Nullable Integers:** Integer count columns use nullable integer types (`Int64`) so `0` (confirmed zero) remains distinct from `NaN` (unknown, not published, or suppressed).
- **Missing vs. Zero vs. Suppressed:**
  - `0` — Confirmed zero count or `0.0%` share.
  - `NaN` — Unknown or not published in the source table. Also used when a derived value cannot be established from the published data.
  - `is_suppressed = True` (with the hidden value set to `NaN`) — At least one value in the row is withheld under `PROBLEM.md` §5, or masked in the original source.
- **Privacy Rule:**
  - **Course totals are shown, even when below 5:** places, applications, first preferences, placements and first-year registrations per course (and CNA phase), and ratios derived only from them.
  - **Subgroups below 5 are suppressed:** any breakdown by sex, entry route, one-year outcome or similar, including values derivable from a percentage. This applies even when the source displays them.
  - **Complementary suppression:** further cells are hidden when a suppressed value could be recovered from a total or from 100%.
  - **Scores:** `last_placed_score` and `mean_placed_score` are suppressed when the course and phase has 1–4 placements, because they describe very few identifiable people.
  - **No personal data:** no names, identifiers or applicant-level rows are retained.
  - Transcriptions in `data/raw/` keep the source values for validation only.
- **Unit of Observation:** Each table defines a strict row grain; CNA phases (`1`, `2`, `3`) are never summed as distinct individuals.

---

## 1. `cna_admissions.parquet` / `.csv` (DGES CNA Statistics)

**Grain:** One row per `(academic_year, inst_code, course_code, phase)`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `academic_year` | `string` | `YYYY/YY` | `"2023/24"` … `"2026/27"` | Academic cycle of the Concurso Nacional de Acesso (CNA) |
| `inst_code` | `string` | Text code | `"3243"`, `"3053"`, `"3118"` | Official DGES institution/school code (`3243` = UPTomar / ESTA) |
| `inst_name` | `string` | Text | `"UPTomar - ESTA"` | Standardized short name of institution/school |
| `course_code` | `string` | Text code | `"L143"`, `"L275"`, `"L052"` | Official DGES degree code |
| `course_name` | `string` | Text | `"Informática e Tecnologias Multimédia"` | Official *licenciatura* title |
| `cnaef_code` | `string` | Text code | `"481"` | CNAEF field of education code (`481` = *Ciências Informáticas*) |
| `is_target` | `bool` | Boolean | `True` / `False` | `True` for ITM (`3243/L143`), `False` for benchmark courses |
| `phase` | `Int64` | Phase number | `1`, `2`, `3` | CNA application phase |
| `places` | `Int64` | Count | `>= 0` | Available places (*vagas*) published for the course and phase |
| `first_preferences` | `Int64` | Count | `>= 0`, `NaN` | Applications listing this course as 1st choice in this phase |
| `total_applications` | `Int64` | Count | `>= 0`, `NaN` | Total preferences (choices 1–6) in this phase (`NaN` if omitted in summary PDF) |
| `placements` | `Int64` | Count | `>= 0` | Allocation events (*colocados*) in this course and phase (not unique people across phases). Can exceed `places` (e.g. `3118/L052`, Phase 2) |
| `last_placed_score` | `float` | Points (`0–200`) | `>= 0.0`, `NaN` | Official entry score of the last placed applicant, using the source's explicitly reported `Nota de Candidatura do Último Colocado pelo Contingente Geral`. `NaN` if this specific metric is blank or not published, or if suppressed (1–4 placements). Do not substitute the mean score of placed students. |
| `placement_to_place_ratio` | `float` | Ratio | `>= 0.0`, `NaN` | `placements / places` (`NaN` when `places == 0` or missing) |
| `first_pref_to_place_ratio` | `float` | Ratio | `>= 0.0`, `NaN` | `first_preferences / places` (`NaN` when `places == 0` or missing) |
| `is_suppressed` | `bool` | Boolean | `True` / `False` | `True` if a value in the row is withheld under the Privacy Rule |

**Raw inputs:** `data/raw/dges/*_transcribed.csv` (one file for ITM, one for the two benchmark courses).

### Source-validation notes (internal, not for publication)

- **2025/26, Phase 1, course `3243/L143`:** The source reports a mean `Nota de Candidatura`, but leaves `Nota de Candidatura do Último Colocado pelo Contingente Geral` blank. Therefore, `last_placed_score` must remain `NaN`. These are different statistics and the mean must not replace the last-placed score.
- **2024/25, Phase 1, course `3243/L143`:** The summary table reports `Média dos Colocados` as `132,4`, whereas `ec24_f1_3243L143.pdf` reports `132.3`. Preserve the extracted source value according to the chosen authoritative source and document the discrepancy in `02_prepare_check.ipynb`; do not silently reconcile the two figures.

---

## 2. `dges_pdf_breakdown.parquet` / `.csv` (DGES Course PDFs)

**Grain:** One row per `(academic_year, phase, inst_code, course_code)`. Only the courses and phases with a PDF.

| Column | Type | Unit / Format | Description |
|---|---|---|---|
| `source_file` | `string` | File name | PDF the row was parsed from |
| `academic_year`, `inst_code`, `course_code` | `string` | As in table 1 | Course and CNA cycle |
| `phase` | `Int64` | `1`, `2` | CNA application phase |
| `candidates`, `placed` | `Int64` | Count, `NaN` | Course totals |
| `candidates_first_option` | `Int64` | Count, `NaN` | Course total, same measure as `first_preferences` |
| `placed_first_option` | `Int64` | Count, `NaN` | Subgroup: placed applicants for whom this was the 1st choice |
| `candidates_male`, `candidates_female` | `Int64` | Count, `NaN` | Subgroup by sex |
| `placed_male`, `placed_female` | `Int64` | Count, `NaN` | Subgroup by sex |
| `mean_placed_score` | `float` | Points (`0–200`), `NaN` | Mean `Nota de Candidatura` of placed applicants |
| `is_suppressed` | `bool` | Boolean | `True` if a value in the row is withheld under the Privacy Rule |

---

## 3. `registrations_gap.parquet` / `.csv` (IPT Activity Reports & DGEEC)

**Grain:** One row per `(academic_year, inst_code, programme_scope, course_code)`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `academic_year` | `string` | `YYYY/YY` | `"2023/24"` … `"2026/27"` | Enrolment academic year |
| `inst_code` | `string` | Text code | `"3243"`, `"3240"` | School code for course rows; `"3240"` (institution) for `all_licenciaturas` rows |
| `programme_scope` | `string` | Enum | `"course"`, `"all_licenciaturas"` | Granularity reported by source |
| `course_code` | `string` | Text code | `"L143"`, `"ALL_LIC"` | Official course code (`"ALL_LIC"` when source reports aggregate *licenciaturas* only) |
| `reference_date` | `string` | `YYYY-MM-DD` | `"2025-12-31"` | Official reporting cut-off date in the source |
| `places_total` | `Int64` | Count | `>= 0`, `NaN` | Total intake places across admission routes (excluding CTeSP/Master/microcredentials). `NaN` for ITM: the 2025 report gives no all-route places per course, and CNA places must not be substituted |
| `new_registrations` | `Int64` | Count | `>= 0`, `NaN` | First-year, first-time enrolled students (*inscritos 1.º ano, 1.ª vez*) |
| `place_registration_gap` | `Int64` | Count | Integer, `NaN` | `places_total - new_registrations` (positive = unfilled capacity) |
| `source_id` | `string` | Text code | `"SRC-21"` | Foreign key to `docs/sources.csv` |

**Raw input:** `data/raw/ipt/registrations_transcribed.csv`, from the IPT *Relatório de Atividades e Contas 2025* (Quadros 9, 10 and 16).

---

## 4. `infocursos_indicators.parquet` / `.csv` (DGEEC InfoCursos)

**Grain:** One row per `(inst_code, course_code, indicator_name, cohort_window, category)`. Only `3243/L143`, `3053/L275` and `3118/L052`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `inst_code` | `string` | Text code | `"3243"`, `"3053"`, `"3118"` | InfoCursos `CodigoUnidadeOrganica` (not `CodigoEstabelecimento`) |
| `course_code` | `string` | Text code | `"L143"`, `"L275"`, `"L052"` | Official DGES degree code |
| `indicator_name` | `string` | Enum | `"Formas Ingresso"`, `"Situacao Apos 1 Ano"` | InfoCursos indicator block (excludes `Numero Inscritos`) |
| `cohort_window` | `string` | `YYYY/YY–YYYY/YY` | `"2023/24–2024/25"`, `"2022/23–2023/24"` | Pooled entry cohorts. Windows from the 2025 and 2026 workbooks overlap, so they are not independent |
| `category` | `string` | Text | `"PercentagemOutrosRegimes"`, `"PercentagemNaoEncontradosEnsinoSuperior"` | InfoCursos column name, unchanged. Report `...NaoEncontradosEnsinoSuperior` as *"not enrolled in national higher education one year later"* |
| `share_pct` | `float` | Percentage (`0–100`) | `0.0`–`100.0`, `NaN` | Published share for `category`; `NaN` when suppressed |
| `is_suppressed` | `bool` | Boolean | `True` / `False` | `True` if the implied count is 1–4, or the cell is hidden to protect one that is |

**Cohort note:** for `Situacao Apos 1 Ano` in the 2026 workbook, the year column disagrees with the technical note. The note (entry cohorts 2022/23 and 2023/24) is used.

---

## 5. `itm_curriculum_plans.parquet` / `.csv` (Curriculum Comparison)

**Grain:** One row per `(plan_version, year, semester, uc_order, uc_name)`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `plan_version` | `string` | Enum | `"despacho_9184_2020"`, `"previous_portal"`, `"current_2026"` | *Despacho n.º 9184/2020*; the portal's *Plano anterior*; the portal's *Plano Curricular* |
| `year` | `Int64` | Study year | `1`, `2`, `3` | Curricular year of the 3-year *licenciatura* |
| `semester` | `Int64` | Semester | `1`, `2` | Semester within the curricular year |
| `uc_order` | `Int64` | Sequence | `>= 1` | Row order within `(plan_version, year, semester)` |
| `uc_code` | `string` | Text code | `"814350"`, `NaN` | Institutional curricular unit code (`NaN` for the Despacho) |
| `uc_name` | `string` | Text | `"Algoritmos e Estruturas de Dados"` | Official Portuguese name of the curricular unit |
| `scientific_area` | `string` | Acronym | `"INF"`, `"TM"`, `"MAT"`, `"CSH"`, `"IP"`, `"IA"` | Area as given by each source, abbreviated. Areas are classified differently between plans |
| `ects` | `float` | Credits | `5.0`, `6.0`, `20.0` | ECTS of the unit |
| `is_optional` | `bool` | Boolean | `True` / `False` | `True` if elective, `False` if mandatory |

### Source-validation notes

- *Estágio* and *Projeto* are alternatives (20 ECTS): count only one when totalling.
- `despacho_9184_2020` and `current_2026` total 180 ECTS. `previous_portal` totals 170: the portal lists only *Estágio*/*Projeto* in year 3, semester 2.
- The portal states no academic year or despacho for either tab. The label `current_2026` reflects the retrieval year.