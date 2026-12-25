# Repository instructions

## Project

This is a Python 3.12 reproducible analysis project comparing entry demand and intake for ITM (DGES `3243/L143`) with selected programmes. It combines published DGES, DGEEC/InfoCursos, and IPT source material into checked Pandas data products for notebooks and reporting.

Read `docs/PROBLEM.md` before changing scope or methodology. Read `docs/WORKPLAN.md` for deliverables and phase status. Use `docs/data-dictionary.md` as the schema reference for processed data and `docs/sources.csv` as the source registry.

## Setup and commands

Create the project environment from the repository root:

```powershell
conda env create -f environment.yml
conda activate litm-project
```

Preferred validation commands:

```powershell
ruff format .
ruff check .
pytest
```

For a non-mutating formatting check:

```powershell
ruff format --check .
```

Run one test module or one test:

```powershell
pytest tests/test_metrics.py
pytest tests/test_metrics.py::test_compute_cna_phase_metrics_keeps_phases_separate
```

Run the processing pipeline:

```powershell
python -m src.pipeline
```

Useful pipeline overrides use `--registry`, `--dges`, `--infocursos`, and `--out`. The pipeline writes availability and processed outputs under `data/processed/` and a run manifest named `pipeline_manifest.json`.

Run notebooks in this order, using Restart and Run All after an upstream change:

1. `notebooks/00_question_register.ipynb`
2. `notebooks/01_acquire_extract.ipynb`
3. `notebooks/02_prepare_check.ipynb`
4. `notebooks/03_analysis.ipynb`
5. `notebooks/04_figures.ipynb`

## Architecture

- `src/io/` loads and normalizes external sources. `dges_summary.py` handles transcribed DGES course-guide summaries; `infocursos.py` handles supported workbook sheets; `registry.py` validates `docs/sources.csv` and resolves local source files.
- `src/transform/metrics.py` derives per-phase CNA ratios, small-cell flags, route shares, and one-year-not-enrolled shares.
- `src/validate/checks.py` contains shared uniqueness, control-total, and zero-safe ratio helpers.
- `src/pipeline.py` is the orchestration entry point: registry audit, DGES normalization and metrics, target-institution InfoCursos extraction, and manifest generation.
- `tests/` mirrors the major source, validation, and metric modules. Some workspace-dependent tests skip when raw data is absent.

The primary data flow is: source registry and raw published files in `data/raw/` -> normalized and checked Pandas DataFrames -> processed tables and a manifest in `data/processed/` -> notebook analysis and reporting in `outputs/`.

## Domain and counting conventions

- Preserve DGES and institution identifiers as text. The target and comparison keys are `3243/L143`, `3053/L275`, and `3118/L052`.
- Academic years use forms such as `2023/24`; CNA phases are separate integer values `1`, `2`, and `3`. Never sum placement events across phases and present them as a count of distinct people.
- Distinguish `0`, missing/unknown (`NA`), and suppressed values. Do not convert unknown or suppressed values to zero.
- Suppress published granular counts from `1` through `4` (`N < 5`); keep confirmed zero values visible and set derived small-cell/ratio values to missing as appropriate.
- Apply ratios only with the matching population and period; use `safe_ratio()` or equivalent zero-denominator protection.
- `last_placed_score` means the explicitly reported general-contingent last-placed score. Do not substitute a mean placement score or another score statistic.
- The one-year indicator must be described as “not enrolled in national higher education one year later”; it does not imply transfer, employment, or permanent departure.
- For InfoCursos, exclude the `Numero Inscritos` sheet in licenciatura analysis. It mixes scope that is not limited to first-cycle programmes.

## Data and code conventions

- Use `string` for identifiers and codes, nullable `Int64` for integer counts, and pandas nullable/NumPy types rather than plain float types where missing counts must remain distinct from zero.
- Enforce explicit row keys. DGES summary rows must be unique on `(academic_year, inst_code, course_code, phase)`; registry rows must have a unique `source_id`.
- Keep source filenames and source metadata traceable through `docs/sources.csv`, source IDs, and notebook/processed data documentation.
- Preserve each source’s grain and reported labels. Do not silently reconcile source discrepancies; document discrepancies and the chosen authoritative value.
- Use only published aggregates. Do not add names, candidate identifiers, or candidate-level raw rows to the repository.
- Keep notebook outputs and regenerated tables traceable to the source and calculation; a notebook change should be reproducible with the notebook run order.
