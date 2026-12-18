# Requirements

This file answers research question 1: *What do users need from a tool that
estimates data center emissions by state?*

**Status: first draft.** I wrote these user stories from the proposal and from the
problems I saw in the literature. I will check them with two or three possible
users (students or analysts) and with my advisor, and then update this file.

## Users

| User | Who | Main goal |
|---|---|---|
| Student | A student who learns about the climate effect of AI | Understand the numbers and the assumptions |
| Analyst | A person who works on energy or climate policy | Get a quick, clear estimate for a state and a range |
| Researcher | A person who writes about data center emissions | Compare methods and studies, and repeat the results |

## User stories

Priority (MoSCoW): **Must** = the tool is not useful without it. **Should** = important,
but the tool works without it. **Could** = nice to have. **Won't** = not in this version.

| ID | User story | Priority |
|---|---|---|
| US1 | As an analyst, I want to choose a state and see the emissions of its data centers, so that I get a number fast. | Must |
| US2 | As an analyst, I want to type my own electricity number, so that I can use newer or local data. | Must |
| US3 | As a student, I want to change the AI share, so that I see how much the AI part depends on this assumption. | Must |
| US4 | As an analyst, I want to see a low, medium and high AI case (10%, 15%, 20%) together, so that I see a range and not only one number. | Must |
| US5 | As a researcher, I want to see the result with a second emission rate (grid subregion), so that I know how much the choice of rate changes the result. | Must |
| US6 | As a researcher, I want to compare the result with other studies and see why they differ, so that I can trust or question the numbers. | Must |
| US7 | As a student, I want to see where every number comes from, so that I can check it. | Must |
| US8 | As an analyst, I want to download the results as a CSV file, so that I can use them in my own work. | Must |
| US9 | As a new user, I want to install and start the tool in less than 15 minutes, so that I can use it without help. | Must |
| US10 | As a researcher, I want automatic tests, so that I can trust that the tool gives the same results as the Excel prototype. | Must |
| US11 | As a developer, I want to add a new state or a new year by adding data rows, without changing the code, so that the tool can grow. | Should |
| US12 | As an analyst, I want to see several states in one table or chart, so that I can compare them. | Could |
| US13 | As a researcher, I want a market-based method, hourly data, water use or crypto-mining. | Won't (this version) |

## Other requirements (quality)

| ID | Requirement | How I will check it |
|---|---|---|
| Q1 | Correct: the tool gives the same results as the Excel prototype (difference below 0.01 Mt). | Unit tests |
| Q2 | Tested: at least 80% of the code is covered by tests. | Coverage report |
| Q3 | Repeatable: another person installs the tool and gets the same results in less than 15 minutes. | Repeat test with one person |
| Q4 | Easy to use: users finish three tasks and fill in the SUS questionnaire. | Usability test (about 10 users) |
| Q5 | Open: free public data only, open-source licence (MIT), code on GitHub. | Check the repository |
| Q6 | Honest: the tool shows that the AI share is an assumption and that all numbers are estimates. | Review of the web page |

## Where each requirement is in the tool (traceability)

Status: **Done** = built and tested. **Partly** = built, but something is missing.
**To do** = not built yet.

| ID | Where in the tool | Test | Status |
|---|---|---|---|
| US1 | `app.py` (state list), `estimate.py` | `test_app_shows_virginia_total`, `test_base_case_with_state_rate` | Done |
| US2 | `app.py` (checkbox and number field), `estimate(mwh=...)` | `test_own_electricity_number_is_used` | Partly: no test of the web page part |
| US3 | `app.py` (slider 0-30%) | `test_app_texas_and_slider`, `test_ai_share_in_estimate` | Done |
| US4 | - | - | To do: the page shows one AI share at a time |
| US5 | `estimate(method="subregion")` | `test_subregion_rate`, `test_change_between_two_methods` | Partly: only Virginia, Texas and California |
| US6 | `checks.py`, `app.py` (Compare with other studies) | `test_checks.py`, `test_app_shows_comparison_for_virginia` | Done |
| US7 | `app.py` (How it works), `data/DATA_SOURCES.md` | - | Partly: sources are named, but not every number has a link on the page |
| US8 | `app.py` (download button) | - | Partly: no test |
| US9 | `README.md` (How to run) | - | To check in the repeat test (Q3) |
| US10 | `tests/`, `.github/workflows/tests.yml` | 31 tests on every push | Done |
| US11 | `data/*.csv` | `test_data_files_load` | Partly: a new EPRI state works, but the state code list and the subregion list are in the code (`estimate.py`), and there is only one year |
| US12 | - | - | To do (Could) |
| Q1 | `tests/test_calc.py` | base, subregion and change tests | Done |
| Q2 | - | - | To do: measure coverage |
| Q3, Q4 | - | - | To do: user tests |
| Q5 | `LICENSE`, `data/` | - | Done |
| Q6 | `app.py` (intro text, slider caption) | - | Partly: the page says "estimate", but it does not say clearly that the AI share is an assumption |

## Gaps found (next work on the tool)

1. Show the low, medium and high AI case together (US4).
2. Add tests for the download button and for the own-electricity field on the web page (US2, US8).
3. Move the state code list into a data file, so that new states need no code change (US11).
4. Measure test coverage (Q2).
5. Say on the page that the AI share is an assumption (Q6).
