from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def test_app_runs_without_error():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception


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
    assert len(at.info) == 1
