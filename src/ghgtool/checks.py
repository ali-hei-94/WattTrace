"""Checks: compare the tool results with published numbers.

1. compare_with_studies: my result for a state next to other studies,
   and which part makes the difference (electricity or emission rate).
2. national_check: the simple method for the whole U.S. next to LBNL (2024).
3. capacity_check: EPRI electricity for Virginia must be below full load of
   the JLARC capacity (5,050 MW x 8,760 h).
"""
import math

import pandas as pd

from .calc import emissions_tonnes
from .data import DATA_DIR, load_electricity

HOURS_PER_YEAR = 8760


def load_other_studies(path=None):
    """Numbers of other studies (data/other_studies.csv)."""
    return pd.read_csv(path or DATA_DIR / "other_studies.csv", encoding="utf-8-sig")


def load_check_values(path=None):
    """Reference values for the checks (data/check_values.csv). Returns a dict key -> value."""
    df = pd.read_csv(path or DATA_DIR / "check_values.csv", encoding="utf-8-sig")
    return dict(zip(df["key"], df["value"].astype(float)))


def compare_with_studies(state, my_mwh, my_tonnes):
    """Compare my result for one state with other studies.

    Mine / theirs = (electricity mine / theirs) x (rate mine / theirs).
    The factor that is further from 1 is the main reason for the difference.
    Returns an empty table if no study has numbers for this state.
    """
    studies = load_other_studies()
    studies = studies[studies["state"] == state]
    my_mt = my_tonnes / 1e6
    my_rate = my_tonnes / my_mwh * 1000  # g CO2e per kWh

    rows = []
    for _, s in studies.iterrows():
        their_rate = s["emissions_mt"] / s["electricity_twh"] * 1000  # g per kWh
        elec_factor = (my_mwh / 1e6) / s["electricity_twh"]
        rate_factor = my_rate / their_rate
        if abs(math.log(elec_factor)) > abs(math.log(rate_factor)):
            reason = "Mostly electricity"
        else:
            reason = "Mostly emission rate"
        rows.append({
            "Study": s["study"],
            "Period": s["period"],
            "Their electricity (TWh)": s["electricity_twh"],
            "Their emissions (Mt)": s["emissions_mt"],
            "Their rate (g/kWh)": their_rate,
            "My emissions (Mt)": my_mt,
            "My rate (g/kWh)": my_rate,
            "Mine / theirs": my_mt / s["emissions_mt"],
            "Electricity: mine / theirs": elec_factor,
            "Rate: mine / theirs": rate_factor,
            "Main reason": reason,
        })
    return pd.DataFrame(rows)


def national_check():
    """Simple method for the whole U.S. (176 TWh x eGRID U.S. rate), next to LBNL (2024)."""
    v = load_check_values()
    simple_t = emissions_tonnes(v["us_dc_mwh_2023"], v["us_co2e_lb_per_mwh_2023"])
    lbnl_t = v["lbnl_us_dc_tonnes_2023"]
    lbnl_intensity_t = v["us_dc_mwh_2023"] * v["lbnl_us_dc_kg_per_kwh"]  # MWh x t/MWh
    return {
        "simple_mt": simple_t / 1e6,
        "lbnl_mt": lbnl_t / 1e6,
        "ratio_to_lbnl": simple_t / lbnl_t,
        "lbnl_intensity_mt": lbnl_intensity_t / 1e6,
        "ratio_to_lbnl_intensity": simple_t / lbnl_intensity_t,
    }


def capacity_check():
    """EPRI electricity for Virginia as a share of full load of the JLARC capacity. Must be below 1."""
    v = load_check_values()
    full_load_mwh = v["va_capacity_mw"] * HOURS_PER_YEAR
    epri_mwh = float(load_electricity().loc["Virginia", "mwh_2023"])
    share = epri_mwh / full_load_mwh
    return {"epri_mwh": epri_mwh, "full_load_mwh": full_load_mwh, "share": share, "ok": share < 1}
