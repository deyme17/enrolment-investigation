# PROBLEM: enrolment-investigation

What we investigate, for whom, and what the evidence can and cannot say.
Execution schedule and deliverables are in [`WORKPLAN.md`](docs/WORKPLAN.md).

---

## 1. Goal and audience

**Investigation:** How students enter the *Licenciatura em Informática e Tecnologias Multimédia (ITM)* at UPTomar, how entry demand and intake compare with similar courses and earlier years, and what can be observed regarding the current/new curriculum.

| Audience | Decision they face | What they need from us |
|---|---|---|
| Course director (ITM) | Review recruitment, positioning, and student support | How ITM demand, placements, and intake behave over time and versus peers |
| School leadership (ESTA) | Coordinate recruitment and entry routes | Which entry routes contribute to registered intake and where gaps occur |
| Rectorate (UPTomar) | Assess field-level and institutional patterns | Whether ITM trends reflect a broader field/regional shift or course-specific dynamics |

**Core question:** *Is ITM intake low compared with available places, earlier years, or comparable courses—and which measure, population, and period support that comparison?*

---

## 2. Scope

* **Primary focus:** *Licenciatura em Informática e Tecnologias Multimédia (ITM)*, UPTomar / ESTA, DGES code `3243/L143` (stored as text), CNAEF `481` (*Ciências Informáticas*).
* **Study level:** Strictly **1st-cycle *licenciatura* (180 ECTS)**; CTeSP and master's programmes are excluded from intake counts.
* **Comparison group (CNAEF `481`, public polytechnic *licenciaturas*, similar institutional scale):**
  * *Licenciatura em Informática e Multimédia* — Instituto Politécnico de Castelo Branco (`3053/L275`)
  * ~~*Licenciatura em Engenharia Informática* — Instituto Politécnico de Santarém (regional polytechnic benchmark; R/A-Ef 596/2011/AL02)~~ - Dados Estatísticos de Candidaturas Anteriores: Não Disponíveis
  * *Licenciatura em Engenharia Informática e Multimédia* — Instituto Politécnico de Lisboa / ISEL (`3118/L052`, disciplinary benchmark)
* **Time windows (subject to source availability):**
  * **Multi-year / pre-2026 baseline:** Available historical CNA / DGEEC / InfoCursos years prior to the latest intake cycle (e.g., `2023/24–2025/26` for recent admission cycles; earlier cohorts where InfoCursos indicators apply).
  * **Latest / current cycle (`2026/27`):** Curriculum context only; admissions and registration data for this cycle are not included (see §3).

---

## 3. Methodological limitations

* **Association, not causation:** Historical and cross-course comparisons describe patterns; they do not prove why applicants chose or avoided a course or isolate one curriculum/policy factor from national demand, place quotas, or exam cutoffs.
* **Source lags and population mismatches:** Different datasets cover different cohorts, reference dates, and programme scopes (for example, InfoCursos indicators lag behind the latest intake year, and placement totals do not equal completed registrations).
* **Incomplete post-entry follow-up:** For the most recent `2026/27` intake, downstream outcomes such as one-year retention/status are not yet available.
* **Latest cycle not covered:** CNA `2026/27` results and `2026/27` ITM registrations are not included: the DGES file could not be retrieved and the registrations are not yet published. Admission comparisons cover `2023/24–2025/26`.
* **Beyond admissions numbers:** Decisions on course capacity, curriculum structure, or continuation also depend on teaching resources, academic goals, and institutional priorities.

---

## 4. Question register

Status values: `planned`, `investigating`, `revised`, `deferred`, `unanswered`, `answered`. A question can be both `revised` and `answered`; answers and their limits are in [`RESULTS.md`](docs/RESULTS.md).

| ID | Question | Audience | Primary source | Status |
|---|---|---|---|---|
| Q1 | How did first-preference demand for ITM evolve across available CNA cycles, compared with selected similar *licenciaturas*? | Course director | DGES CNA statistics (`2023/24–2025/26`) | answered |
| Q2 | How did the placement-to-place ratio for ITM change by CNA phase (1, 2), keeping each phase separate rather than summing across phases? | Course director | DGES CNA phase results | revised, answered |
| Q3 | Do similar placement counts for ITM mask differences in first-choice demand? | Course director | DGES CNA statistics | answered |
| Q4 | How many first-year, first-time registrations did ITM have, and what is the gap between places and registrations across all UPTomar *licenciaturas*? | Course director, school leadership | IPT Activity Report 2025 | revised, answered |
| Q5 | Which entry routes contribute to ITM registered intake across the cohorts covered by available data? | School leadership | InfoCursos (`Formas Ingresso`) | revised, answered |
| Q6 | What share of each available ITM cohort is not enrolled in national higher education one year later, and how does it compare with benchmark courses? | Course director, rectorate | InfoCursos (`Situacao Apos 1 Ano`) | revised, answered |
| Q7 | Are observed demand and intake patterns specific to ITM or shared across the CNAEF `481` comparison group? | Rectorate | DGES, DGEEC, InfoCursos | answered |
| Q8 | What is documented about the new/current study plan (structure, ECTS, effective status/registration) and what questions remain open for early `2026/27` intake? | Course director | IPT course page, *Diário da República* / DGES | revised, answered |

### Revision log

| Date | Change | Reason |
|---|---|---|
| 2026-12-26 | Q4 no longer asks for an ITM place–registration gap | The IPT 2025 report gives ITM registrations, but no places across all entry routes per course |
| 2026-12-26 | Q8 covers three plan versions | Neither plan on the IPT portal matches *Despacho n.º 9184/2020* |
| 2026-12-26 | Privacy rule (§5) now allows course totals below 5 | Hiding them removed the measures needed for Q1–Q3; subgroups and scores stay protected |
| 2026-12-27 | Admission comparisons end at `2025/26`; Q1 source updated | CNA 2026 could not be retrieved and `2026/27` registrations are not published |
| 2026-12-29 | Q2 covers Phases 1 and 2 only | The processed DGES course-guide data has no Phase 3 |
| 2026-12-29 | Q5 source is InfoCursos only | No IPT entry-route figures are used in the analysis |

---

## 5. Key definitions & rules

**Definitions**
* **Applicant / preference:** One candidate / one ordered course choice (up to 6 per CNA phase).
* **Place / placement:** Capacity offered (*vagas*) / an allocation to a candidate in a specific competition and phase.
* **Registered student:** Enrolled student according to the source's reference date (e.g., 31 December in IPT activity reports).
* **First-year, first-time student:** First enrolment in the 1st year of *this* programme (may have prior higher education elsewhere).
* **Cohort:** All students first enrolled in ITM in a given academic year.
* **UPTomar / IPT:** Same institution; join records using official institution and school codes (`3243`), not names alone.
* **Course total:** A published count for a whole course (and CNA phase): places, applications, first preferences, placements, first-year registrations.
* **Subgroup:** Any breakdown of a course total, such as by sex, entry route or one-year outcome.

**Counting, source & privacy rules**
* Define the unit of observation (person, preference, or placement event) before aggregating; never sum placements across CNA phases as distinct individuals.
* Never treat unknown/suppressed values as zero, and never compute ratios with a zero denominator.
* In InfoCursos, `Numero Inscritos` covers CTeSP and master's programmes (not *licenciaturas*), and *"Other entry routes"* does not isolate CTeSP diploma holders.
* Report the one-year attrition metric strictly as *"not enrolled in national higher education one year later"* (it does not distinguish transfer abroad, workforce entry, or later return).
* Use published aggregates only. Do not retain names, identifiers, or raw candidate-level HTML.
* Course totals may be shown, including values below 5.
* Suppress or merge any **subgroup** with **$N < 5$**, and hide further cells where the value could otherwise be recovered.
* Suppress last-placed and mean scores when a course and phase has 1–4 placements.