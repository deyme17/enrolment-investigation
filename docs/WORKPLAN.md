# WORKPLAN: enrolment-investigation

Execution plan for [`PROBLEM.md`](PROBLEM.md). Individual project for *Armazenamento de Grandes Volumes de Dados* (LITM, 2026-2027).

---

## 1. Deliverables

| # | Deliverable | Requirement | Status |
|---|---|---|---|
| D1 | One-page proposal | Audiences, decisions, priorities, scope, inspected sources, limitations | [✓] |
| D2 | Question register | Notebook table (`PROBLEM.md` §4): audience, decision, population, period, measure, source, status | [✓] |
| D3 | Process report (PDF) | ~5-8 pages (excl. references/appendices); every figure traceable to source and calculation | [✓] |
| D4 | Leadership presentation (PDF) | 6-8 slides; 8-min talk + 5-min individual defence | [ ] |
| D5 | Reproducible code | Notebooks or `src/` with explicit run order and checks | [✓] |
| D6 | Supporting files | `README.md`, `environment.yml`, `sources.csv`, `data-dictionary.md`, `data/raw`, `data/processed`, `outputs/` | [✓] |
| D7 | Optional dashboard | Supports D3/D4 only; needs launch steps and static view | [ ] |
| D8 | Final ZIP (Teams) | Report, slides PDF, and supporting files | [ ] |

---

## 2. Phases

### Phase 0: Setup
* [✓] Create `environment.yml` and repo skeleton (see §3) with `.gitignore` blocking raw personal data.
* [✓] Configure `pyproject.toml` (`ruff` and `pytest`) and start `AI_LOG.md` (date, tool, purpose, verified output).

### Phase 1: Domain and scope
* [✓] Review CNA rules (`eligibility → ordered choices → allocation → registration`) and entry routes (CNA, CTeSP holders, M23, international, transfer/re-entry).
* [✓] Lock definitions (applicant vs. preference, place vs. placement, registered, first-year first-time) and verify IPT (`3243`) vs. UPTomar codes.
* [✓] Confirm benchmark *licenciaturas* (CNAEF `481`, public polytechnic, comparable scale) and verify DGES/institution codes (including Santarém).
* [✓] Document curriculum details and the status of the new/current plan (`2026/27` vs. *Despacho n.º 9184/2020* / IPT tabs) in `sources.csv`.

### Phase 2: Questions and proposal (D1)
* [✓] Populate the 8-question register (`Q1`–`Q8`) with bounded population, period, measure, source, and status.
* [✓] Submit the one-page proposal (**D1**) for feedback.

### Phase 3: Source inspection and small extracts
Inspect one table/source first (population, period, row meaning, manual spot-check) before scaling up:
* [✓] Log publisher, URL, retrieval date, period, table/file, and reuse terms in `sources.csv`.
* [✓] DGES course guide (`3243/L143`) and CNA phase PDFs: keep codes as text; keep years and phases separate.
* [✓] IPT course page plan tabs: capture compact structured tables with retrieval date.
* [✓] InfoCursos: inspect `Formas Ingresso` and `Situacao Apos 1 Ano`; exclude `Numero Inscritos` for *licenciaturas*.
* [✓] DGEEC and 2025 IPT Activity Report (pp. 54-55, Quadros 9-10): verify `615` places vs. `419` new *licenciatura* registrations and check `2026/27` ITM registration availability (`Q4`).
* [✓] Keep applicant-level lists out by default; update `Q1`–`Q8` statuses and log changes.

### Phase 4: Preparation and checks
* [✓] Spot-check extracted rows/totals against originals; keep codes as text; separate `0`, missing, and suppressed values.
* [✓] Deduplicate with explicit row-uniqueness keys and log before/after counts.
* [✓] Assert join-key uniqueness, list unmatched rows, and explain row-count changes.
* [✓] Match population, phase, and period on every ratio/trend; guard against zero denominators.
* [✓] Write `data/processed/*`, `data-dictionary.md`, and `pytest` data checks.

### Phase 5: Analysis and interpretation
* [✓] Track first-preference demand vs. places for ITM against benchmark courses (`Q1`, `Q3`, `Q7`).
* [✓] Compute placement-to-place ratios per CNA phase without summing placements across phases as people (`Q2`).
* [✓] Assess place-to-registration gaps (`Q4`), pre-change entry routes (`Q5`), one-year *"not enrolled in national higher education one year later"* shares (`Q6`), and new/current plan evidence (`Q8`).
* [✓] Separate **findings**, **possible explanations**, and **proposed actions**; note open questions and internal data needed in future work.

### Phase 6: Reporting and defence
* [✓] Draft report (**D3**, 5-8 pages).
* [ ] Draft presentation (**D4**, 6-8 slides, 8 min).
* [ ] Prepare for the 5-minute defence: trace any number to source/code and justify or adjust analysis logic live.

### Phase 7: Freeze and submit
* [✓] Restart kernel and run all notebooks/scripts in order; verify outputs match **D3** and **D4**.
* [✓] Pass `ruff format --check .`, `ruff check .`, and `pytest`.
* [✓] Run a privacy scan (no names, IDs, or raw candidate-row snapshots); complete `README.md`, `sources.csv`, `data-dictionary.md`, and `AI_LOG.md`; upload **D8** ZIP to Teams.

---

## 3. Repository layout

```text
enrolment-investigation/
├── README.md
├── docs/
│   ├── PROBLEM.md
│   ├── WORKPLAN.md
│   ├── RESULTS.md
│   ├── sources.csv
│   ├── data-dictionary.md
│   └── AI_LOG.md
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 00_question_register.ipynb
│   ├── 01_prepare_check.ipynb
│   └── 02_analysis.ipynb
├── environment.yml
├── pyproject.toml
├── src/
├── tests/
└── outputs/
```
