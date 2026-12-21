"""Read the CSV files in the data folder."""
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def load_electricity(path=None):
    """Data center electricity per state (EPRI 2024, Table 2). Index = state name."""
    df = pd.read_csv(path or DATA_DIR / "EPRI2024_Table2_top15_states.csv", encoding="utf-8-sig")
    df = df.rename(columns={"State": "state", "2023 MWh/y": "mwh_2023"})
    return df.set_index("state")[["mwh_2023"]]


def load_state_rates(path=None):
    """State emission rates (eGRID2023, sheet ST23). Index = two-letter state code."""
    df = pd.read_csv(path or DATA_DIR / "eGRID2023_state_ST23.csv", encoding="utf-8-sig")
    df = df.rename(columns={"State": "code", "CO2e output rate (lb/MWh)": "co2e_lb_per_mwh"})
    return df.set_index("code")[["co2e_lb_per_mwh"]]


def load_state_info(path=None):
    """State name -> two-letter code and eGRID subregion (data/state_info.csv).

    The subregion is empty if no subregion is chosen for the state yet.
    """
    df = pd.read_csv(path or DATA_DIR / "state_info.csv", encoding="utf-8-sig", keep_default_na=False)
    return df.set_index("state")[["code", "subregion"]]


def load_subregion_rates(path=None):
    """Subregion emission rates (eGRID2023, sheet SRL23). Index = subregion code."""
    df = pd.read_csv(path or DATA_DIR / "eGRID2023_subregion_SRL23.csv", encoding="utf-8-sig")
    df = df.rename(columns={"Subregion": "code", "CO2e output rate (lb/MWh)": "co2e_lb_per_mwh"})
    return df.set_index("code")[["co2e_lb_per_mwh"]]
