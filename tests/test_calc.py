"""First tests. The expected numbers come from the Excel data file
(Data_Collection_VA_TX_CA.xlsx), checked by hand against EPRI 2024 and eGRID2023 rev2."""
import pytest

from ghgtool.calc import ai_part, emissions_tonnes, percent_change
from ghgtool.data import load_electricity, load_state_rates, load_subregion_rates
from ghgtool.estimate import estimate

MT = 1_000_000  # tonnes in one million tonnes


def test_formula_on_simple_numbers():
    # 1000 MWh x 1000 lb/MWh = 1,000,000 lb = 453.592 tonnes
    assert emissions_tonnes(1000, 1000) == pytest.approx(453.592, rel=1e-4)


def test_negative_electricity_is_rejected():
    with pytest.raises(ValueError):
        emissions_tonnes(-1, 500)


def test_percent_change():
    assert percent_change(base=100, new=110) == pytest.approx(10.0)
    assert percent_change(base=100, new=90) == pytest.approx(-10.0)


def test_ai_part_is_a_share_of_the_total():
    assert ai_part(8.0, 0.15) == pytest.approx(1.2)
    with pytest.raises(ValueError):
        ai_part(8.0, 1.5)


# State rate (base case): expected Mt CO2e from the Excel file
@pytest.mark.parametrize("state, expected_mt", [
    ("Virginia", 8.29),
    ("Texas", 7.63),
    ("California", 1.67),
])
def test_base_case_with_state_rate(state, expected_mt):
    result = estimate(state, method="state")
    assert result.tonnes / MT == pytest.approx(expected_mt, abs=0.005)


# Subregion rate: expected Mt CO2e from the Excel file
@pytest.mark.parametrize("state, expected_mt", [
    ("Virginia", 9.16),
    ("Texas", 7.29),
    ("California", 1.82),
])
def test_subregion_rate(state, expected_mt):
    result = estimate(state, method="subregion")
    assert result.tonnes / MT == pytest.approx(expected_mt, abs=0.005)


@pytest.mark.parametrize("state, expected_pct", [
    ("Virginia", 10.5),
    ("Texas", -4.5),
    ("California", 8.9),
])
def test_change_between_two_methods(state, expected_pct):
    base = estimate(state, method="state").tonnes
    new = estimate(state, method="subregion").tonnes
    assert percent_change(base, new) == pytest.approx(expected_pct, abs=0.05)


def test_ai_share_in_estimate():
    result = estimate("Virginia", method="state", ai_share=0.15)
    assert result.ai_tonnes == pytest.approx(result.tonnes * 0.15)


def test_unknown_state_gives_clear_error():
    with pytest.raises(ValueError, match="Atlantis"):
        estimate("Atlantis", method="state")


def test_unknown_method_gives_clear_error():
    with pytest.raises(ValueError, match="method"):
        estimate("Virginia", method="magic")


def test_data_files_load():
    assert len(load_electricity()) == 15
    assert load_state_rates().loc["VA", "co2e_lb_per_mwh"] == pytest.approx(539.599)
    assert load_subregion_rates().loc["SRVC", "co2e_lb_per_mwh"] == pytest.approx(596.326)


def test_own_electricity_number_is_used():
    result = estimate("Virginia", method="state", mwh=1000)
    assert result.mwh == 1000
    assert result.tonnes == pytest.approx(1000 * 539.599 * 0.00045359237)
