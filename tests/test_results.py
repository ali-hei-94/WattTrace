"""Tests for the AI cases, the state info file and the result table."""
import pytest

from ghgtool.calc import AI_CASES, ai_cases
from ghgtool.data import load_electricity, load_state_info
from ghgtool.estimate import STATE_CODE, STATE_SUBREGION
from ghgtool.results import results_table

LOW, MEDIUM, HIGH = "AI low 10% (Mt CO2e)", "AI medium 15% (Mt CO2e)", "AI high 20% (Mt CO2e)"


def test_ai_cases_are_10_15_20_percent():
    assert AI_CASES == {"Low": 0.10, "Medium": 0.15, "High": 0.20}
    assert ai_cases(10.0) == pytest.approx({"Low": 1.0, "Medium": 1.5, "High": 2.0})


# Expected AI parts (Mt CO2e, state rate) from the Excel file, sheet Calculation
@pytest.mark.parametrize("state, low, medium, high", [
    ("Virginia", 0.83, 1.24, 1.66),
    ("Texas", 0.76, 1.14, 1.53),
    ("California", 0.17, 0.25, 0.33),
])
def test_ai_cases_match_excel(state, low, medium, high):
    row = results_table(state, 0.15).iloc[0]
    assert row[LOW] == pytest.approx(low, abs=0.005)
    assert row[MEDIUM] == pytest.approx(medium, abs=0.005)
    assert row[HIGH] == pytest.approx(high, abs=0.005)


def test_results_table_has_both_methods_for_test_states():
    table = results_table("Virginia", 0.15)
    assert list(table["Method"]) == ["State rate", "Subregion rate"]
    assert table.loc[1, "Total (Mt CO2e)"] == pytest.approx(9.16, abs=0.005)


def test_results_table_without_subregion_has_one_row():
    assert list(results_table("Oregon", 0.15)["Method"]) == ["State rate"]


def test_results_table_uses_own_electricity():
    table = results_table("Virginia", 0.15, mwh=10_000_000)
    # 10,000,000 MWh x 539.599 lb/MWh x 0.00045359237 = 2.4476 Mt
    assert table.loc[0, "Total (Mt CO2e)"] == pytest.approx(2.4476, abs=0.0001)


def test_results_table_csv_has_all_columns():
    csv = results_table("Texas", 0.2).to_csv(index=False)
    header = csv.splitlines()[0]
    for col in ["Method", "Total (Mt CO2e)", "AI part (Mt CO2e)", LOW, MEDIUM, HIGH]:
        assert col in header


def test_state_info_file_covers_all_epri_states():
    info = load_state_info()
    assert set(info.index) == set(load_electricity().index)
    assert info["code"].str.len().eq(2).all()
    assert STATE_CODE["Virginia"] == "VA"
    assert STATE_SUBREGION == {"Virginia": "SRVC", "Texas": "ERCT", "California": "CAMX"}
