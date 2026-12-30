#let author = "Dmytro Shcherbynskyi"
#let student-id = "83166"

#set document(title: "Understanding entry into ITM at UPTomar", author: author)
#set page(paper: "a4", margin: (x: 2.2cm, y: 2cm), numbering: "1")
#set text(size: 10.5pt, lang: "en")
#set par(justify: true)
#set heading(numbering: "1.1")
#show heading: set block(above: 1.3em, below: 0.8em)
#set table(stroke: 0.5pt + luma(170), inset: 5pt)
#show table: set text(size: 9pt)
#show table: set par(justify: false)
#show table.cell.where(y: 0): strong
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.caption: set text(size: 9pt)
#show figure: set block(breakable: false)

#align(center)[
  #text(17pt, weight: "bold")[Understanding entry into ITM at UPTomar]

  _Licenciatura em Informática e Tecnologias Multimédia_ (`3243/L143`)

  Armazenamento de Grandes Volumes de Dados · LITM 2026–2027 · Project 1

  #author (#student-id) · #datetime.today().display("[day]/[month]/[year]")
]

#block(fill: luma(240), inset: 9pt, radius: 3pt, width: 100%)[
  *Summary.* By national-competition (CNA) measures, ITM intake is low compared with its places and with ISEL, but not clearly different from IPCB. In Phase 1 it had 1 to 4 first preferences and 1 to 4 placements for 25–26 places (2023/24–2025/26). The CNA is only one entry route: ITM recorded 22 first-year, first-time registrations in 2025/26, and `Outros Regimes` was its largest route in both available cohort windows. In the 2022/23–2023/24 cohorts, 40.5% of ITM students were not enrolled in national higher education one year later.
]

= Problem and audience

A count of placed applicants does not show whether a course attracts students, how they arrive or what happens to them. The core question is: _is ITM intake low compared with available places, earlier years or comparable courses, and which measure, population and period support that comparison?_

#figure(
  table(columns: (auto, 1fr, 1fr), align: left,
    table.header[Audience][Decision][Evidence needed],
    [Course director], [Recruitment, positioning, student support], [Demand, placements and intake over time and against peers],
    [School leadership (ESTA)], [Coordination of entry routes], [Routes that contribute to registered intake],
    [Rectorate], [Field and institutional patterns], [Whether the pattern is specific to ITM],
  ),
  caption: [Intended audiences and decisions.],
)

*Comparison group.* Two public polytechnic _licenciaturas_ in CNAEF 481 (_Ciências Informáticas_): _Informática e Multimédia_ at IPCB (`3053/L275`) and _Engenharia Informática e Multimédia_ at ISEL (`3118/L052`), used as a disciplinary benchmark. ISEL is much larger in places and demand, so comparisons with it use ratios where possible. _Engenharia Informática_ at IP Santarém was considered and dropped because no statistics on earlier applications were available. Only 180 ECTS _licenciaturas_ are counted; CTeSP and master's programmes are excluded.

= Admission domain

A public _licenciatura_ can be entered through the CNA or through other routes, such as the competition for CTeSP diploma holders, M23, international admission, transfer and re-entry. In the CNA, an eligible applicant orders up to six institution/course pairs per phase, receives at most one placement per phase, and must then complete registration. Three consequences shape this analysis:

- A *first preference* is a choice, a *placement* is an allocation and a *registration* is an enrolment. They are different events.
- A later placement can replace an earlier one, so placements are never summed across phases as distinct people.
- CNA places are not the places across all entry routes, so they are not compared with total registrations.

= Questions and priorities

CNA demand and placement (Q1–Q3) came first because they test the initial concern directly. Registration and routes (Q4–Q5) show what CNA counts miss. Later status (Q6), comparison (Q7) and the study plan (Q8) give context. The full register is in Appendix A.

The questions changed as the sources were inspected:

- *Q2* covers Phases 1 and 2 only, because the processed course-guide data has no Phase 3.
- *Q4* no longer asks for an ITM place–registration gap: the IPT report gives ITM registrations but not its places across all routes.
- *Q5* uses InfoCursos only.
- *Q8* compares three plan versions, because neither plan on the IPT portal matches _Despacho n.º 9184/2020_.
- Admission comparisons end at 2025/26. The DGES 2026 file could not be retrieved, and 2026/27 registrations are not yet published.

= Data acquisition and preparation

== Sources

Only published aggregates are used. Each source is recorded in `sources.csv` with publisher, URL, retrieval date, period and reuse notes.

#figure(
  table(columns: (1.3fr, 1.3fr, auto), align: left,
    table.header[Source][Used for][IDs],
    [DGES course guides, historical summaries], [Places, first preferences, placements (Q1–Q3, Q7)], [SRC-01, 07, 08],
    [DGES CNA course PDFs], [Parsed course and subgroup breakdowns], [SRC-02, 03, 09–16, 18, 19],
    [IPT _Relatório de Atividades e Contas 2025_], [Places and registrations (Q4)], [SRC-21],
    [DGEEC InfoCursos 2025 and 2026], [Entry routes and one-year status (Q5–Q7)], [SRC-06, 17],
    [_Despacho n.º 9184/2020_ and IPT course page], [Study plans (Q8)], [SRC-20, 22],
  ),
  caption: [Main sources.],
)

== Pipeline

DGES summaries, IPT figures and study plans were transcribed to CSV; course PDFs and InfoCursos workbooks are read by code. `python -m src.pipeline` writes each table as CSV and Parquet, plus a run manifest. `02_analysis.ipynb` reads only these processed tables.

#figure(
  table(columns: (1.4fr, 2fr, auto), align: (left, left, right),
    table.header[Processed table][One row per][Rows],
    [`cna_admissions`], [year, institution, course, phase], [18],
    [`dges_pdf_breakdown`], [year, institution, course, phase], [12],
    [`registrations_gap`], [year, institution, scope, course], [2],
    [`infocursos_indicators`], [institution, course, indicator, cohort window, category], [72],
    [`itm_curriculum_plans`], [plan version, year, semester, order, unit], [83],
  ),
  caption: [Prepared tables and their grain.],
)

== Checks and rules

- Institution and course codes are stored as text. Row keys are asserted to be unique.
- Zero, unknown and suppressed values are kept distinct. No ratio is computed with a zero or missing denominator.
- The DGES summary loader rejects placements or first preferences that exceed total applications.
- The 2026 InfoCursos year column for one-year status disagrees with its technical note. The note (2022/23 and 2023/24 cohorts) was followed.
- For ITM, 2025/26 Phase 1 has a mean score but no published last-placed score. It stays missing and the mean does not replace it.

*Privacy.* No names, identifiers or applicant-level rows are retained in the processed data. Course totals are shown even below 5. Subgroups of 1–4 are suppressed, with further cells hidden where a value could be recovered. Last-placed and mean scores are suppressed when a course and phase has 1–4 placements.

= Analysis and findings

== First-preference demand (Q1)

#figure(
  table(columns: (1fr, auto, auto, auto), align: (left, right, right, right),
    table.header[Phase 1: first preferences / places][2023/24][2024/25][2025/26],
    [ITM], [3 / 25], [4 / 26], [1 / 26],
    [IPCB], [2 / 35], [1 / 35], [2 / 35],
    [ISEL], [96 / 80], [89 / 88], [31 / 94],
  ),
  caption: [First preferences and places. Source: SRC-01, 07, 08.],
)

#figure(image("figures/q1_first_preferences.png", width: 100%),
  caption: [Phase 1 first-choice demand. Source: DGES (SRC-01, 07, 08).])

ITM and IPCB had similarly low demand. ISEL was far higher but fell sharply in 2025/26. With counts this small, ITM's change from 4 to 1 should not be read as a trend.

== Placement-to-place ratio by phase (Q2)

The ratio is placements divided by places for the same course, year and phase.

#figure(
  table(columns: (1fr, auto, auto, auto, auto), align: (left, center, right, right, right),
    table.header[Course][Phase][2023/24][2024/25][2025/26],
    [ITM], [1], [0.16], [0.15], [0.04],
    [ITM], [2], [0.00], [0.00], [0.00],
    [IPCB], [1], [0.06], [0.06], [0.06],
    [IPCB], [2], [0.03], [0.00], [0.09],
    [ISEL], [1], [1.00], [1.00], [0.48],
    [ISEL], [2], [1.20], [2.50], [0.76],
  ),
  caption: [Placement-to-place ratios. Source: SRC-01, 07, 08.],
)

#figure(image("figures/q2_placement_to_place.png", width: 100%),
  caption: [Placement-to-place ratio by phase. Source: DGES (SRC-01, 07, 08).])

A ratio above 1 means more placements than the places published for that phase. ISEL had only 5 and 2 places in Phase 2 in the first two years, so those ratios are very sensitive to small changes. For ITM, one placement changes the Phase 1 ratio by about 0.04.

== Placements and first-choice demand (Q3)

#figure(
  table(columns: (1fr, auto, auto, auto), align: (left, right, right, right),
    table.header[Phase 1: placements / first preferences][2023/24][2024/25][2025/26],
    [ITM], [4 / 3], [4 / 4], [1 / 1],
    [IPCB], [2 / 2], [2 / 1], [2 / 2],
    [ISEL], [80 / 96], [88 / 89], [45 / 31],
  ),
  caption: [Placements and first preferences. Source: SRC-01, 07, 08.],
)

ITM and IPCB had low counts of both measures, so they show no clear difference. ISEL's scale is too different to test whether similar placements hide different demand. These totals do not show whether the same applicants are counted in both measures.

== Registrations and capacity (Q4)

#figure(
  table(columns: (1fr, auto, auto, auto), align: (left, right, right, right),
    table.header[As at 31 December 2025][Places][New registrations][Gap],
    [All UPTomar _licenciaturas_], [615], [419], [196],
    [ITM], [not published], [22], [not calculated],
  ),
  caption: [First-year, first-time registrations in 2025/26. Source: SRC-21.],
)

Across all _licenciaturas_, registrations equalled 68% of places (419 / 615). This figure does not apply to ITM. ITM's 22 registrations show that CNA placements alone do not describe its intake, although the two counts cover different populations and should not be subtracted.

== Entry routes (Q5)

#figure(
  table(columns: (1fr, auto, auto), align: (left, right, right),
    table.header[ITM route share][2022/23–2023/24][2023/24–2024/25],
    [`Outros Regimes`], [67.6%], [76.6%],
    [CNA, first option], [16.2%], [suppressed],
  ),
  caption: [Selected ITM entry routes. Source: InfoCursos (SRC-06, 17).],
)

`Outros Regimes` was the largest route in both windows. The windows share the 2023/24 cohort, so they are not independent and their difference is not a trend. The category does not isolate CTeSP diploma holders, and these shares do not describe the 2025/26 registrations.

== One year later (Q6)

#figure(
  table(columns: (1fr, auto, auto), align: (left, right, right),
    table.header[Not enrolled one year later][Earlier window][2022/23–2023/24],
    [ITM], [25.8%#super[a]], [40.5%],
    [IPCB], [27.1%#super[b]], [33.8%],
    [ISEL], [2.9%#super[a]], [3.6%],
  ),
  caption: [Share not enrolled in national higher education one year later. #super[a] 2021/22–2022/23. #super[b] 2022/23 only. Source: SRC-06, 17.],
)

#figure(image("figures/q6_not_enrolled_1y_later.png", width: 82%),
  caption: [One-year status, 2022/23–2023/24 cohorts. Source: InfoCursos (SRC-06, 17).])

In the common window, ITM's share was higher than IPCB's and far higher than ISEL's. The earlier windows overlap with it and differ between courses. This is not a confirmed dropout rate: students may have paused, started work, studied abroad or returned later.

== Is the pattern specific to ITM? (Q7)

Low CNA demand appears at ITM and IPCB but not at ISEL. It is therefore not unique to ITM, nor common to all three courses. These data cannot show whether the cause is the field, the institution, the location or the course, and three courses do not represent CNAEF 481.

== Study plans (Q8)

#figure(
  table(columns: (1fr, auto, auto, auto, auto, auto, auto, auto), align: (left, right, right, right, right, right, right, right),
    table.header[Plan version (ECTS)][INF][IA][TM][MAT][IP][CSH][Total],
    [_Despacho n.º 9184/2020_], [90], [0], [34], [18], [20], [18], [180],
    [Portal, previous plan], [90], [0], [24], [23], [20], [13], [170],
    [Portal, current plan], [83], [47], [0], [30], [20], [0], [180],
  ),
  caption: [ECTS by scientific area, counting _Estágio_ and not the alternative _Projeto_. Source: SRC-20, 22.],
)

The current plan lists 47 ECTS in an AI area (IA) and no Multimedia Technologies (TM) area. Only 10 units have exactly the same name in the current plan and the 2020 _Despacho_. Sources classify areas differently, so this is not a strict comparison. The previous plan totals 170 because the portal lists only _Estágio_/_Projeto_ in year 3, semester 2.

The portal gives no academic year or despacho for its plans. As a student of the course, I started on the new plan in 2026/27; I found no official publication of it.

= Interpretation and proposed actions

== Possible explanations (not tested)

- *Demand:* location, institution, course content, or a national fall in applicants in 2025/26.
- *Intake:* other entry routes may account for much of the difference between CNA placements and registrations.
- *One year later:* work, finances, housing, travel, student profile or unmet expectations.
- *New plan:* a stronger AI focus may change who is interested. Data for 2023/24–2025/26 cannot show this.

== Proposed actions

#figure(
  table(columns: (auto, 1fr, 1fr), align: left,
    table.header[Audience][Action][Reason],
    [Course director], [Ask new students why and how they entered ITM, and follow up with students who leave. Do not treat 2025/26 alone as a trend.], [Q1, Q6: low counts and unknown reasons],
    [School leadership (ESTA)], [Track places and registrations by entry route every year, and plan recruitment for those routes as well as the CNA.], [Q4, Q5: CNA counts give a partial picture],
    [Rectorate], [Extend the comparison to more CNAEF 481 courses and years before drawing field-level conclusions.], [Q7: the pattern differs across three courses],
  ),
  caption: [Actions linked to findings.],
)

= Limitations and future work

- CNA 2026 results and 2026/27 registrations are not included.
- Sources cover different cohorts, reference dates and populations.
- ITM and IPCB counts are very small, and some subgroup values are suppressed.
- Registrations and entry-route figures do not allow a full comparison across the three courses.
- The comparisons are descriptive and do not show causes.

*Data needed next:* ITM places and registrations by entry route (groups below 5 suppressed), year-by-year one-year outcomes, CNA results for all public polytechnic CNAEF 481 courses, national applicant totals, and the official publication of the new plan.

= Reproducibility and AI assistance

Create the environment from `environment.yml`, run `python -m src.pipeline`, then run the notebooks in order: `00_question_register`, `01_prepare_check`, `02_analysis`. Code checks use `ruff` and `pytest`. Column definitions are in `data-dictionary.md`.

AI tools (Claude, Gemini, Copilot and ChatGPT) assisted with planning, documentation, code, tests, review and the drafting of this report. Purposes and checks are recorded in `AI_LOG.md`. This is individual work.

#heading(numbering: none)[References]

#set par(justify: false)
- DGES. Course guides and CNA statistics, ITM: #link("https://www.dges.gov.pt/guias/detcursopi.asp?codc=L143&code=3243")
- DGES. IPCB course: #link("https://www.dges.gov.pt/guias/detcursopi.asp?codc=L275&code=3053")
- DGES. ISEL course: #link("https://www.dges.gov.pt/guias/detcursopi.asp?frame=1&codc=L052&code=3118")
- DGEEC. InfoCursos datasets: #link("https://infocursos.medu.pt/bds.asp")
- IPT. _Relatório de Atividades e Contas 2025:_ #link("https://portal2.ipt.pt/media/manager.php?cmd=file&target=m1_NTc0MTg")
- IPT. ITM study plans: #link("https://portal2.ipt.pt/pt/Cursos/abt/L_-_ITM/")
- _Diário da República._ Despacho n.º 9184/2020: #link("https://files.diariodarepublica.pt/2s/2020/09/188000000/0029000293.pdf")

#heading(numbering: none)[Appendix A: Question register]

#table(columns: (auto, 1fr, auto), align: left,
  table.header[ID][Question][Status],
  [Q1], [How did first-preference demand for ITM evolve, compared with similar courses?], [answered],
  [Q2], [How did the placement-to-place ratio change by CNA phase?], [revised, answered],
  [Q3], [Do similar placement counts mask differences in first-choice demand?], [answered],
  [Q4], [How many new registrations did ITM have, and what is the gap across all UPTomar _licenciaturas_?], [revised, answered],
  [Q5], [Which entry routes contribute to ITM registered intake?], [revised, answered],
  [Q6], [What share of each cohort is not enrolled in national higher education one year later?], [revised, answered],
  [Q7], [Are the patterns specific to ITM or shared across the comparison group?], [answered],
  [Q8], [What is documented about the new and current study plans, and what remains open?], [revised, answered],
)