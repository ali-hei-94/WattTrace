"""Build the result table that the web page shows and the user can download."""
import pandas as pd

from .calc import AI_CASES, ai_cases
from .estimate import STATE_SUBREGION, estimate

MT = 1_000_000  # tonnes in one million tonnes
METHODS = [("state", "State rate"), ("subregion", "Subregion rate")]


def results_table(state, ai_share, mwh=None):
    """One row per method (state rate, and subregion rate if set for the state).

    Columns: method, electricity, rate, total, AI part for the chosen share,
    and AI part for the low, medium and high case. Emissions in million tonnes CO2e.
    """
    rows = []
    for method, label in METHODS:
        if method == "subregion" and state not in STATE_SUBREGION:
            continue
        r = estimate(state, method=method, ai_share=ai_share, mwh=mwh)
        row = {
            "Method": label,
            "Electricity (MWh)": r.mwh,
            "Rate (lb CO2e/MWh)": r.rate_lb_per_mwh,
            "Total (Mt CO2e)": r.tonnes / MT,
            "AI part (Mt CO2e)": r.ai_tonnes / MT,
        }
        for name, value in ai_cases(r.tonnes).items():
            row[f"AI {name.lower()} {AI_CASES[name]:.0%} (Mt CO2e)"] = value / MT
        rows.append(row)
    return pd.DataFrame(rows)
