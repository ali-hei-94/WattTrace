"""Tests for the checks (comparison with published numbers)."""
import pytest

from ghgtool.checks import (
    capacity_check,
    compare_with_studies,
    load_check_values,
    load_other_studies,
    national_check,
)
from ghgtool.estimate import estimate


def _compare(state):
    r = estimate(state)
    return compare_with_studies(state, r.mwh, r.tonnes).set_index("Study")


def test_other_studies_file_has_three_states():
    df = load_other_studies()
    assert set(df["state"]) == {"Virginia", "Texas", "California"}
    assert (df["electricity_twh"] > 0).all() and (df["emissions_mt"] > 0).all()


def test_virginia_vs_guidi():
    row = _compare("Virginia").loc["Guidi et al. (2024)"]
    assert row["Their rate (g/kWh)"] == pytest.approx(576.1, abs=0.1)
    assert row["My rate (g/kWh)"] == pytest.approx(244.8, abs=0.1)
    assert row["Mine / theirs"] == pytest.approx(0.275, abs=0.001)
    assert row["Main reason"] == "Mostly emission rate"


def test_factors_multiply_to_ratio():
    for state in ["Virginia", "Texas", "California"]:
        for _, row in _compare(state).iterrows():
            product = row["Electricity: mine / theirs"] * row["Rate: mine / theirs"]
            assert product == pytest.approx(row["Mine / theirs"], rel=1e-9)


def test_maji_uses_same_electricity():
    # Maji et al. use EPRI electricity, like this tool, so only the rate differs.
    row = _compare("Texas").loc["Maji et al. (2025)"]
    assert row["Electricity: mine / theirs"] == pytest.approx(1.0, abs=0.001)
    assert row["Main reason"] == "Mostly emission rate"


def test_state_without_studies_gives_empty_table():
    r = estimate("Oregon")
    assert compare_with_studies("Oregon", r.mwh, r.tonnes).empty


def test_national_check():
    c = national_check()
    assert c["simple_mt"] == pytest.approx(61.5, abs=0.05)
    assert c["lbnl_mt"] == 74.0
    assert c["ratio_to_lbnl"] == pytest.approx(0.83, abs=0.005)
    assert c["lbnl_intensity_mt"] == pytest.approx(59.8, abs=0.05)
    assert c["ratio_to_lbnl_intensity"] == pytest.approx(1.03, abs=0.005)


def test_virginia_capacity_check():
    c = capacity_check()
    assert c["full_load_mwh"] == 5050 * 8760
    assert c["share"] == pytest.approx(0.765, abs=0.001)
    assert c["ok"]


def test_check_values_have_sources():
    v = load_check_values()
    assert v["va_capacity_mw"] == 5050
    assert v["us_co2e_lb_per_mwh_2023"] == pytest.approx(770.884)
