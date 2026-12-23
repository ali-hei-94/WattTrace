# Design

This file answers research question 2: *How can the tool be designed so that it is
simple, repeatable and easy to extend?* The requirements are in
[requirements.md](requirements.md).

## 1. Architecture: four parts

The tool is called **WattTrace**. It has four parts. Each part has one job. Data is only in CSV files, not in the code.

```mermaid
flowchart LR
    D[("Data files - CSV<br/>EPRI, eGRID, other studies, check values")]
    L["1. Data loader<br/>data.py"]
    C["2. Calculation engine<br/>calc.py, estimate.py, results.py"]
    K["3. Checks<br/>checks.py"]
    W["4. Dashboard<br/>app.py - Streamlit"]
    U(("User"))
    D --> L
    L --> C
    L --> K
    C --> K
    C --> W
    K --> W
    W --> U
    U -- "state, own electricity, AI share" --> W
```

| Part | File | Job |
|---|---|---|
| Data files | `data/*.csv` | Electricity by state (EPRI 2024), emission rates (eGRID2023), state codes and subregions, numbers of other studies, values for the checks |
| 1. Data loader | `src/ghgtool/data.py` | Read the CSV files and give clean tables |
| 2. Calculation engine | `src/ghgtool/calc.py`, `src/ghgtool/estimate.py`, `src/ghgtool/results.py` | The formula (MWh x rate x 0.00045359237), AI part and three AI cases, change in percent; `estimate()` for a state; `results_table()` for the page and the CSV download |
| 3. Checks | `src/ghgtool/checks.py` | Compare with other studies; U.S. total against LBNL; Virginia against JLARC capacity |
| 4. Dashboard | `app.py` | Web page: inputs, results, table, chart, comparison, download |
| Tests | `tests/` | Unit tests for parts 1-3, page tests for part 4 |
| Automatic tests | `.github/workflows/tests.yml` | Run all tests on GitHub after every push |

## 2. Use cases (UML use case diagram)

```mermaid
flowchart LR
    S(("Student"))
    A(("Analyst"))
    R(("Researcher"))
    subgraph Tool["WattTrace"]
        UC1(["Estimate emissions of a state"])
        UC2(["Use own electricity number"])
        UC3(["Change the AI share"])
        UC4(["Compare two emission rates"])
        UC5(["Compare with other studies"])
        UC6(["See the sources"])
        UC7(["Download results as CSV"])
    end
    S --> UC1
    S --> UC3
    S --> UC6
    A --> UC1
    A --> UC2
    A --> UC3
    A --> UC7
    R --> UC1
    R --> UC4
    R --> UC5
    R --> UC6
    R --> UC7
```

| Use case | User stories |
|---|---|
| Estimate emissions of a state | US1, US4 |
| Use own electricity number | US2 |
| Change the AI share | US3, US4 |
| Compare two emission rates | US5 |
| Compare with other studies | US6 |
| See the sources | US7 |
| Download results as CSV | US8 |

## 3. Main flow (what happens when a user picks a state)

```mermaid
sequenceDiagram
    actor User
    participant W as Dashboard (app.py)
    participant E as estimate()
    participant L as Data loader
    participant K as Checks
    User->>W: choose state and AI share
    W->>E: estimate(state, method, ai_share, mwh)
    E->>L: load electricity and emission rate
    L-->>E: numbers from the CSV files
    E-->>W: result (MWh, rate, tonnes, AI tonnes)
    W->>K: compare_with_studies(state, MWh, tonnes)
    K-->>W: comparison table
    W-->>User: metrics, table, chart, comparison
```

## 4. Design decisions

| Decision | Why |
|---|---|
| Python and pandas | Free, common in research, easy to read |
| Streamlit for the web page | A web page with little code; runs on the user's computer |
| Data in CSV files, not in the code | A user can check every number; new rows need no code change |
| Calculation separate from the web page | The formula can be tested without the page, and used in other programs |
| Location-based method (GHG Protocol Scope 2) | Uses public grid rates; no company contracts are needed |
| Two emission rates (state and subregion) | Shows how much the result depends on this choice |
| Checks as a separate part | Validation (research question 3) is part of the tool, not only of the thesis |
| Tests and GitHub Actions | Results stay correct after every change |

## 5. Folder structure

```
datacenter-ghg-tool/
  app.py                 4. dashboard
  data/                  CSV files and DATA_SOURCES.md
  docs/                  requirements.md, design.md
  src/ghgtool/
    data.py              1. data loader
    calc.py              2. formulas
    estimate.py          2. estimate() for one state
    results.py           2. result table for the page and the download
    checks.py            3. checks
  tests/                 unit and page tests
  .github/workflows/     automatic tests
```
