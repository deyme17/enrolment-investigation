# enrolment-investigation

Reproducible analysis of entry into the ITM licenciatura (3243/L143) at UPTomar, comparing the previous study plan with the new plan (first intake 2026/27). Individual project for *Armazenamento de Grandes Volumes de Dados* (LITM, 2026-2027).

Start with [`PROBLEM.md`](docs/PROBLEM.md) (question, scope, rules) and [`WORKPLAN.md`](docs/WORKPLAN.md) (phases, deliverables).
The results of the investigation can be found in [`RESULTS.md`](docs/RESULTS.md), along with all of the charts, interpretations, and conclusions.

## Set up

```bash
conda env create -f environment.yml
conda activate litm-project
```

Additions to the course base environment: `lxml`, `pyarrow`, `pdfplumber`, `pypdf`.

## Run order

1. `notebooks/00_question_register.ipynb`
2. `python -m src.pipeline`
3. `notebooks/01_prepare_check.ipynb`
4. `notebooks/02_analysis.ipynb`

Use **Restart and Run All** after changing any step.

## Check

```bash
ruff format . && ruff check .
pytest
```

## Data and privacy

Only published aggregates are used. No names, identifiers or raw personal-row files belong in this repository. Sources are listed in `sources.csv`; field meanings in `data-dictionary.md`.

## AI assistance

See [`AI_LOG.md`](docs/AI_LOG.md).
