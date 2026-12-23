# WattTrace

**From data center electricity to greenhouse gas emissions.**

WattTrace is an open-source Python tool to estimate GHG emissions from AI data center electricity use (Virginia, Texas, California).

![tests](https://github.com/ali-hei-94/WattTrace/actions/workflows/tests.yml/badge.svg)

## How to run

```
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## How to test

```
pytest -q --cov
```

This also shows how much of the code the tests cover (goal: at least 80%).

## Data

- Electricity: EPRI (2024), Table 2, year 2023.
- Emission rates: EPA eGRID2023 rev2 (state and subregion).
- See `data/DATA_SOURCES.md`.
- State codes and subregions: `data/state_info.csv`.
- Other studies and check values: `data/other_studies.csv` and `data/check_values.csv`.

## Checks

The tool compares its result with other studies (Guidi et al. 2024; Maji et al. 2025).
It splits the difference into two parts: electricity and emission rate.
It also checks the U.S. total against LBNL (2024) and the Virginia number against
the data center capacity from JLARC (2024).

## Documents

- [Requirements (user stories)](docs/requirements.md)
- [Design (architecture and use cases)](docs/design.md)
- [User test plan (tasks and SUS)](docs/user_test_plan.md)
- [Google Form scripts (feedback form and user test form)](docs/forms/)
