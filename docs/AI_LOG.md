# AI Assistance Log (`AI_LOG.md`)

Record of substantive AI assistance used during `enrolment-investigation`, per course guidelines (`info.pdf` §8). No personal records, credentials, or restricted institutional files were shared with external AI services.

| Date | Tool | Purpose | What I checked / my contribution |
|---|---|---|---|
| 2026-12-15 | Claude | Drafted `WORKPLAN.md` and a first `PROBLEM.md` structure from the course brief | I chose the scope (ITM, old versus new plan), wrote the final `PROBLEM.md` (comparison group, periods, questions, rules) and reviewed the plan against the brief |
| 2026-12-15 | Claude | Read Despacho 9184/2020 and a screenshot of the new plan; flagged inconsistencies in `PROBLEM.md` (area taxonomies, unverified codes, start date) | I confirmed that I started on the new plan in 2026/27 and that no despacho for it exists yet; the facts quoted from the despacho were checked against the PDF |
| 2026-12-22 | Gemini | Asked him to update docs/ considering the raw data from sources i found | I serched the sources and found the DGES and InfoCursos data (and `Relatório_ESTT_24-25.pdf` too), then I checked the updates in docs/ against the sources and the data dictionary |
| 2026-12-25 | Copilot | Asked him to you collect all the uppercase constants in src/ in constants.py (update imports) | Ordered that cinstants in the logic order (imo), deleted the dublicated constant with another name |
| 2026-12-25 | ChatGPT | Asked him to make regular expressions for the constants in constants.py | I checked the regexes against the constants and the code |
| 2026-12-25 | ChatGPT | Asked him to make tests for `parse_dges_phase1_pdf` function from `src/io/dges_pdf.py` | I verified tests and fixed imports |
| 2026-12-26 | Claude | Updated `PROBLEM.md`, `data-dictionary.md` | I decided that course totals may be shown without private information; made a review of the wording |
| 2026-12-27 | Copilot | Asked him to map the registered questions from `docs/PROBLEM.md` to the `notebooks/00_question_register.ipynb` table | I checked the mapping |
| 2026-12-28 | Claude | Asked him to check my `01_prepare_check.ipynb` notebook | I fixed some bugs and corrected some text cells |
| 2026-12-29 | Claude | Asked him check my analysis, find mistakes and make chart more beautiful | Edited all the bugs and mistakes that the Claude found, corrected the chart view to make it to my taste |
| 2026-12-30 | Claude | Drafted the Typst report template | Checked the file and finished the report |