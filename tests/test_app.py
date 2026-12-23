from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def test_app_runs_without_error():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception


def test_app_shows_the_name_watttrace():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert at.title[0].value == "WattTrace"


def test_app_shows_virginia_total():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert at.metric[0].value == "8.29 Mt CO2e"
    assert at.metric[1].value == "1.24 Mt CO2e"  # 15% of 8.29


def test_app_texas_and_slider():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.selectbox[0].select("Texas").run()
    at.slider[0].set_value(20).run()
    assert not at.exception
    assert at.metric[0].value == "7.63 Mt CO2e"
    assert at.metric[1].value == "1.53 Mt CO2e"  # 20% of 7.63


def test_app_state_without_subregion_shows_info():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.selectbox[0].select("Oregon").run()
    assert not at.exception
    texts = [i.value for i in at.info]
    assert any("subregion rate is only set" in t for t in texts)
    assert any("No numbers from other studies for Oregon" in t for t in texts)


def test_app_own_electricity_number():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.checkbox[0].check().run()
    at.number_input[0].set_value(10_000_000.0).run()
    assert not at.exception
    # 10,000,000 MWh x 539.599 lb/MWh (Virginia) = 2.45 Mt
    assert at.metric[0].value == "2.45 Mt CO2e"


def test_app_shows_three_ai_cases_and_says_assumption():
    at = AppTest.from_file(APP, default_timeout=30).run()
    cases = at.dataframe[1].value
    assert list(cases.columns) == ["Method", "Low 10%", "Medium 15%", "High 20%"]
    assert round(cases.loc[0, "Low 10%"], 2) == 0.83
    assert round(cases.loc[0, "High 20%"], 2) == 1.66
    captions = " ".join(c.value for c in at.caption)
    assert "assumption" in captions


def test_app_has_csv_download():
    at = AppTest.from_file(APP, default_timeout=30).run()
    buttons = at.get("download_button")
    assert len(buttons) == 1
    assert buttons[0].proto.label == "Download result (CSV)"
    assert buttons[0].proto.url.endswith(".csv")


def test_app_shows_comparison_for_virginia():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception
    assert any(s.value == "Compare with other studies" for s in at.subheader)
    # three tables: result table, AI cases and comparison table
    assert len(at.dataframe) == 3
    studies = list(at.dataframe[2].value["Study"])
    assert studies == ["Guidi et al. (2024)", "Maji et al. (2025)"]
