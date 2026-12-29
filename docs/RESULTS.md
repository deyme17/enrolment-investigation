# RESULTS: enrolment-investigation

Results for the *Licenciatura em Informática e Tecnologias Multimédia* (ITM, `3243/L143`, UPTomar). Questions, definitions and rules are in [`PROBLEM.md`](docs/PROBLEM.md). Calculations are in [`02_analysis.ipynb`](notebooks/02_analysis.ipynb).

**Comparison courses:** *Informática e Multimédia*, IPCB (`3053/L275`), and *Engenharia Informática e Multimédia*, ISEL (`3118/L052`).

## Summary

**Is ITM intake low?** By CNA measures, yes compared with available places and with ISEL, but not clearly compared with IPCB. The CNA is only one entry route, so these figures do not describe total intake.

- ITM had 1 to 4 first preferences and 1 to 4 placements in Phase 1, for 25 or 26 places (2023/24–2025/26).
- ITM had 22 first-year, first-time registrations in 2025/26.
- `Outros Regimes` was the largest entry route in both available cohort windows.
- 40.5% of the 2022/23–2023/24 cohorts were not enrolled in national higher education one year later.

## Q1. First-preference demand

![Phase 1 first preferences and first preferences per place, 2023/24 to 2025/26](../outputs/figures/q1_first_preferences.png)

| Phase 1: first preferences / places | 2023/24 | 2024/25 | 2025/26 |
|---|---|---|---|
| ITM | 3 / 25 | 4 / 26 | 1 / 26 |
| IPCB | 2 / 35 | 1 / 35 | 2 / 35 |
| ISEL | 96 / 80 | 89 / 88 | 31 / 94 |

ITM and IPCB had similarly low demand. ISEL was far higher, but fell in 2025/26. With counts this small, 2025/26 should not be read as a trend for ITM.

*Source: DGES course guides (SRC-01, SRC-07, SRC-08).*

## Q2. Placement-to-place ratio by phase

![Placement-to-place ratio in Phases 1 and 2](../outputs/figures/q2_placement_to_place.png)

| Placements / places | Phase | 2023/24 | 2024/25 | 2025/26 |
|---|---|---|---|---|
| ITM | 1 | 0.16 | 0.15 | 0.04 |
| ITM | 2 | 0.00 | 0.00 | 0.00 |
| IPCB | 1 | 0.06 | 0.06 | 0.06 |
| IPCB | 2 | 0.03 | 0.00 | 0.09 |
| ISEL | 1 | 1.00 | 1.00 | 0.48 |
| ISEL | 2 | 1.20 | 2.50 | 0.76 |

Phases are kept separate. A ratio above 1 means more placements than the places published for that phase. ISEL's Phase 2 had only 5 and 2 places in the first two years, so those ratios are very sensitive to small changes. Phase 3 is not covered.

*Source: DGES course guides (SRC-01, SRC-07, SRC-08).*

## Q3. Placements and first-choice demand

![Phase 1 places, placements and first preferences by course and year](../outputs/figures/q3_placements_vs_first_pref.png)

| Phase 1: placements / first preferences | 2023/24 | 2024/25 | 2025/26 |
|---|---|---|---|
| ITM (`3243/L143`) | 4 / 3 | 4 / 4 | 1 / 1 |
| IPCB (`3053/L275`) | 2 / 2 | 2 / 1 | 2 / 2 |
| ISEL (`3118/L052`) | 80 / 96 | 88 / 89 | 45 / 31 |

ITM and IPCB had low counts of both measures, so they show no clear difference. ISEL's scale is too different to test whether similar placements hide different demand.

*Source: DGES course guides (SRC-01, SRC-07, SRC-08).*

## Q4. Registrations and capacity

![UPTomar licenciaturas: places and new registrations, 2025/26](../outputs/figures/q4_licenciaturas_capacity_gap.png)

| As at 31 December 2025 | Places | New registrations | Gap |
|---|---|---|---|
| All UPTomar *licenciaturas* | 615 | 419 | 196 |
| ITM | not published | 22 | not calculated |

Across all *licenciaturas*, registrations equalled 68% of places. This figure does not apply to ITM, because its places across all entry routes are not available. CNA places must not be used in their place.

*Source: IPT Relatório de Atividades e Contas 2025 (SRC-21).*

## Q5. Entry routes

![ITM share of Outros Regimes and all other routes, by cohort window](../outputs/figures/q5_admission_routes.png)

| ITM route | 2022/23–2023/24 | 2023/24–2024/25 |
|---|---|---|
| `Outros Regimes` | 67.6% | 76.6% |
| CNA, first option | 16.2% | suppressed |

In the chart, `Others` is 100% minus `Outros Regimes`. The two windows share the 2023/24 cohort, so they are not independent. `Outros Regimes` does not isolate CTeSP diploma holders, and these shares do not describe the 22 registrations of 2025/26.

*Source: DGEEC InfoCursos (SRC-06, SRC-17).*

## Q6. Not enrolled in national higher education one year later

![Share not enrolled one year later, 2022/23 to 2023/24 cohorts](../outputs/figures/q6_not_enrolled_1y_later.png)

| Course | 2022/23–2023/24 cohorts |
|---|---|
| ITM | 40.5% |
| IPCB | 33.8% |
| ISEL | 3.6% |

For ITM, the share was 25.8% in the 2021/22–2022/23 window. The two windows share the 2022/23 cohort. This is not a confirmed dropout rate: students may have paused, started work, studied abroad or returned later.

*Source: DGEEC InfoCursos (SRC-06, SRC-17). For the 2026 workbook, cohort years follow the technical note.*

## Q7. Is the pattern specific to ITM?

Low CNA demand appears at both ITM and IPCB, but not at ISEL. It is therefore not unique to ITM, nor common to all three courses. These data cannot show whether the cause is the field, the institution, the location or the course. Three courses do not represent CNAEF `481`.

This answer uses the Q1, Q2 and Q6 figures above.

## Q8. Study plans

![ECTS by scientific area in the three plan versions](../outputs/figures/q8_plans_ects_distribution.png)

| ECTS (excluding *Projeto*) | INF | IA | TM | MAT | IP | CSH | Total |
|---|---|---|---|---|---|---|---|
| Despacho n.º 9184/2020 | 90 | 0 | 34 | 18 | 20 | 18 | 180 |
| Portal, previous plan | 90 | 0 | 24 | 23 | 20 | 13 | 170 |
| Portal, current plan | 83 | 47 | 0 | 30 | 20 | 0 | 180 |

- The current plan lists 47 ECTS in AI (IA) and no Multimedia Technologies (TM) area. Sources classify areas differently, so this is not a strict comparison.
- Only 10 units have exactly the same name in the current plan and the 2020 Despacho.
- The previous plan totals 170 because the portal lists only *Estágio*/*Projeto* in year 3, semester 2.
- The portal gives no academic year or despacho for its plans. The author, a student of the course, started on the new plan in 2026/27. No official publication of it was found.

*Sources: Despacho n.º 9184/2020 (SRC-20) and IPT course page (SRC-22).*

## Possible explanations (not tested)

- **Demand:** location, institution, course content, or a national fall in applicants in 2025/26.
- **Intake:** other entry routes may account for much of the difference between CNA placements and registrations.
- **One year later:** work, finances, housing, travel, student profile or unmet expectations.
- **New plan:** a stronger AI focus may change who is interested. The 2023/24–2025/26 data cannot show this.

## Proposed actions

| Audience | Action |
|---|---|
| Course director | Ask new students why and how they entered ITM, and follow up with students who leave. |
| School leadership (ESTA) | Track places and registrations by entry route every year, and plan recruitment for those routes as well as the CNA. |
| Rectorate | Extend the comparison to more CNAEF `481` courses and years before drawing field-level conclusions. |

## Limitations and missing data

- CNA 2026 results and 2026/27 registrations are not included.
- Sources cover different cohorts and populations.
- ITM and IPCB counts are very small: one applicant changes ITM's ratio by about 0.04.
- Some subgroup values are suppressed to protect privacy.
- The comparisons are descriptive and do not show causes.

**Needed next:** ITM places and registrations by entry route (groups below 5 suppressed), year-by-year one-year outcomes, CNA results for all public polytechnic CNAEF `481` courses, and the official publication of the new plan.