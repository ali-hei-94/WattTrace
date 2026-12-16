"""Put data and formulas together: one function to estimate emissions for a state."""
from dataclasses import dataclass

from .calc import ai_part, emissions_tonnes
from .data import load_electricity, load_state_rates, load_subregion_rates

# State name -> two-letter code (the 15 states in the EPRI table)
STATE_CODE = {
    "Virginia": "VA", "Texas": "TX", "California": "CA", "Illinois": "IL",
    "Oregon": "OR", "Arizona": "AZ", "Iowa": "IA", "Georgia": "GA",
    "Washington": "WA", "Pennsylvania": "PA", "New York": "NY",
    "New Jersey": "NJ", "Nebraska": "NE", "North Dakota": "ND", "Nevada": "NV",
}

# State -> eGRID subregion. Only the three test states for now.
# (Other states can lie in several subregions; this needs a decision before adding them.)
STATE_SUBREGION = {"Virginia": "SRVC", "Texas": "ERCT", "California": "CAMX"}


@dataclass
class Result:
    state: str
    method: str
    mwh: float
    rate_lb_per_mwh: float
    tonnes: float
    ai_tonnes: float | None = None


def estimate(state, method="state", ai_share=None, mwh=None):
    """Estimate yearly CO2e (tonnes) of data centers in one state.

    method "state": use the state emission rate.
    method "subregion": use the eGRID subregion rate.
    ai_share: optional, e.g. 0.15 for 15% of emissions from AI.
    mwh: optional, your own electricity number. If not given, the EPRI 2023 value is used.
    """
    if method not in ("state", "subregion"):
        raise ValueError(f"Unknown method '{method}'. Use 'state' or 'subregion'.")

    electricity = load_electricity()
    if state not in electricity.index or state not in STATE_CODE:
        raise ValueError(f"Unknown state '{state}'. Available: {', '.join(electricity.index)}")
    if mwh is None:
        mwh = float(electricity.loc[state, "mwh_2023"])

    if method == "state":
        rate = float(load_state_rates().loc[STATE_CODE[state], "co2e_lb_per_mwh"])
    else:
        if state not in STATE_SUBREGION:
            raise ValueError(f"No subregion set for '{state}' yet. Available: {', '.join(STATE_SUBREGION)}")
        rate = float(load_subregion_rates().loc[STATE_SUBREGION[state], "co2e_lb_per_mwh"])

    total = emissions_tonnes(mwh, rate)
    ai = ai_part(total, ai_share) if ai_share is not None else None
    return Result(state, method, mwh, rate, total, ai)
