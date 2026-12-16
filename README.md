# datacenter-ghg-tool
Open-source Python tool to estimate GHG emissions from AI data center electricity use (Virginia, Texas, California).

![tests](https://github.com/ali-hei-94/datacenter-ghg-tool/actions/workflows/tests.yml/badge.svg)

## How to run

```
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## How to test

```
pytest -q
```

## Data

- Electricity: EPRI (2024), Table 2, year 2023.
- Emission rates: EPA eGRID2023 rev2 (state and subregion).
- See `data/DATA_SOURCES.md`.
