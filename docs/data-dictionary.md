# Data Dictionary (`data/processed/`)

Definitions, data types, allowed values, and missing-value conventions for all processed datasets in `enrolment-investigation`.

---

## Global Conventions

* **Identifiers & Codes:** Institution (`inst_code`), organic unit (`unit_code`), and course (`course_code`) codes are stored strictly as **string/text** (`string`) to preserve leading zeros and alphanumeric formatting (e.g., `"3243"`, `"L143"`).
* **Nullable Integers:** Integer count columns use nullable integer types (`Int64`) so `0` (confirmed zero) remains distinct from `NaN` (unknown, not published, or suppressed).
* **Missing vs. Zero vs. Suppressed:**
  * `0` — Confirmed zero count or `0.0%` share.
  * `NaN` — Unknown or not published in the source table.
  * `is_suppressed = True` (with numeric count set to `NaN`) — Subgroup masked in source or suppressed per `PROBLEM.md` §5 (`N < 5`).
* **Unit of Observation:** Each table defines a strict row grain; CNA phases (`1`, `2`, `3`) are never summed as distinct individuals.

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
| `placements` | `Int64` | Count | `>= 0` | Allocation events (*colocados*) in this course and phase (not unique people across phases) |
| `last_placed_score` | `float` | Points (`0–200`) | `>= 0.0`, `NaN` | Entry grade of the last placed applicant (`NaN` when `placements == 0`) |
| `placement_to_place_ratio` | `float` | Ratio | `>= 0.0`, `NaN` | `placements / places` (`NaN` when `places == 0` or missing) |
| `first_pref_to_place_ratio` | `float` | Ratio | `>= 0.0`, `NaN` | `first_preferences / places` (`NaN` when `places == 0` or missing) |

---

## 2. `registrations_gap.parquet` / `.csv` (IPT Activity Reports & DGEEC)

**Grain:** One row per `(academic_year, inst_code, programme_scope, course_code)`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `academic_year` | `string` | `YYYY/YY` | `"2023/24"` … `"2026/27"` | Enrolment academic year |
| `inst_code` | `string` | Text code | `"3243"` | Official institution/school code |
| `programme_scope` | `string` | Enum | `"course"`, `"all_licenciaturas"` | Granularity reported by source (`"all_licenciaturas"` for IPT Report Quadros 9–10) |
| `course_code` | `string` | Text code | `"L143"`, `"ALL_LIC"` | Official course code (`"ALL_LIC"` when source reports aggregate *licenciaturas* only) |
| `reference_date` | `string` | `YYYY-MM-DD` | `"2025-12-31"` | Official reporting cut-off date in the source |
| `places_total` | `Int64` | Count | `>= 0`, `NaN` | Total approved intake places across admission routes (excluding CTeSP/Master/microcredentials) |
| `new_registrations` | `Int64` | Count | `>= 0`, `NaN` | First-year, first-time enrolled students (*inscritos 1.º ano, 1.ª vez*) |
| `place_registration_gap` | `Int64` | Count | Integer, `NaN` | `places_total - new_registrations` (positive = unfilled capacity) |
| `source_id` | `string` | Text code | `"SRC-05"` | Foreign key to `docs/sources.csv` |

---

## 3. `infocursos_indicators.parquet` / `.csv` (DGEEC InfoCursos)

**Grain:** One row per `(inst_code, course_code, indicator_name, cohort_window, category)`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `inst_code` | `string` | Text code | `"3243"`, `"3053"`, `"3118"` | Official institution/school code |
| `course_code` | `string` | Text code | `"L143"`, `"L275"`, `"L052"` | Official DGES degree code |
| `indicator_name` | `string` | Enum | `"Formas Ingresso"`, `"Situacao Apos 1 Ano"` | InfoCursos indicator block (excludes `Numero Inscritos`) |
| `cohort_window` | `string` | `YYYY/YY–YYYY/YY` | `"2023/24–2024/25"`, `"2022/23–2023/24"` | Pooled academic years defined in the InfoCursos technical note |
| `category` | `string` | Text | `"CNA"`, `"Outras formas de ingresso"`, `"Sem inscrição no ES nacional"` | Exact category label from InfoCursos (`"Sem inscrição no ES nacional"` reported without inferring reasons) |
| `share_pct` | `float` | Percentage (`0–100`) | `0.0`–`100.0`, `NaN` | Published percentage share for `category` |
| `is_suppressed` | `bool` | Boolean | `True` / `False` | `True` if source masks/omits value due to small cohort size |

---

## 4. `itm_curriculum_plans.parquet` / `.csv` (Curriculum Comparison)

**Grain:** One row per `(plan_version, year, semester, uc_order, uc_name)`.

| Column | Type | Unit / Format | Allowed Values / Example | Description |
|---|---|---|---|---|
| `plan_version` | `string` | Enum | `"previous_2020"`, `"current_2026"` | `"previous_2020"` (*Despacho n.º 9184/2020*) vs. `"current_2026"` (*Plano Curricular* 2026/27) |
| `year` | `Int64` | Study year | `1`, `2`, `3` | Curricular year of the 3-year *licenciatura* |
| `semester` | `Int64` | Semester | `1`, `2` | Semester within the curricular year |
| `uc_order` | `Int64` | Sequence | `>= 1` | Row order within `(plan_version, year, semester)` to guarantee unique key when `uc_code` is absent |
| `uc_code` | `string` | Text code | `"814350"`, `NaN` | Institutional curricular unit code (`NaN` where older gazette/tab omits unit codes) |
| `uc_name` | `string` | Text | `"Algoritmos e Estruturas de Dados"` | Official Portuguese name of the curricular unit |
| `scientific_area` | `string` | Text / Acronym | `"INF"`, `"TM"`, `"MAT"`, `"CSH"`, `"IP"` | Standardized scientific area code |
| `ects` | `float` | Credits | `5.0`, `6.0`, `20.0` | ECTS credits counted toward the 180-ECTS degree total (elective slots counted once per slot, not per offered option) |
| `is_optional` | `bool` | Boolean | `True` / `False` | `True` if elective (*Opção*), `False` if mandatory |