"""Streamlit app: estimate GHG emissions from data center electricity use.
Run with:  streamlit run app.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

import pandas as pd
import streamlit as st

from ghgtool.calc import percent_change
from ghgtool.data import load_electricity
from ghgtool.estimate import STATE_SUBREGION, estimate

MT = 1_000_000

st.set_page_config(page_title="Data Center GHG Estimator", layout="centered")
st.title("Data Center GHG Estimator")
st.write(
    "Estimate the greenhouse gas emissions (CO2e) from the electricity "
    "that data centers use in a U.S. state. This is a location-based estimate "
    "(GHG Protocol, Scope 2)."
)

electricity = load_electricity()

# ---- Inputs ----
with st.sidebar:
    st.header("Inputs")
    state = st.selectbox("State", list(electricity.index), index=list(electricity.index).index("Virginia"))

    default_mwh = float(electricity.loc[state, "mwh_2023"])
    use_own = st.checkbox("Use my own electricity number")
    if use_own:
        mwh = st.number_input("Electricity (MWh per year)", min_value=0.0, value=default_mwh, step=1000.0)
    else:
        mwh = None
        st.caption(f"Electricity: {default_mwh:,.0f} MWh in 2023 (EPRI, 2024)")

    ai_percent = st.slider("Share of emissions from AI (%)", 0, 30, 15)
    st.caption("EPRI (2024) says 10-20%. EPRI (2026) says 15-25%.")

# ---- Calculation ----
rows = []
for method, label in [("state", "State rate"), ("subregion", "Subregion rate")]:
    if method == "subregion" and state not in STATE_SUBREGION:
        continue
    r = estimate(state, method=method, ai_share=ai_percent / 100, mwh=mwh)
    rows.append({
        "Method": label,
        "Electricity (MWh)": r.mwh,
        "Rate (lb CO2e/MWh)": r.rate_lb_per_mwh,
        "Total (Mt CO2e)": r.tonnes / MT,
        "AI part (Mt CO2e)": r.ai_tonnes / MT,
    })
table = pd.DataFrame(rows)

# ---- Results ----
st.subheader(f"Result for {state}")
first = rows[0]
col1, col2 = st.columns(2)
col1.metric("Total emissions", f"{first['Total (Mt CO2e)']:.2f} Mt CO2e")
col2.metric(f"AI part ({ai_percent}%)", f"{first['AI part (Mt CO2e)']:.2f} Mt CO2e")
st.caption("Mt = million metric tonnes. Numbers above use the state rate.")

st.dataframe(
    table.style.format({
        "Electricity (MWh)": "{:,.0f}",
        "Rate (lb CO2e/MWh)": "{:.1f}",
        "Total (Mt CO2e)": "{:.2f}",
        "AI part (Mt CO2e)": "{:.2f}",
    }),
    hide_index=True,
)

if len(rows) == 2:
    change = percent_change(rows[0]["Total (Mt CO2e)"], rows[1]["Total (Mt CO2e)"])
    st.write(f"**Change with the subregion rate: {change:+.1f}%**")
    st.bar_chart(table.set_index("Method")[["Total (Mt CO2e)"]], x_label="", y_label="Mt CO2e", color="#555555", horizontal=True)
else:
    st.info("The subregion rate is only set for Virginia, Texas and California for now.")

st.download_button(
    "Download result (CSV)",
    table.to_csv(index=False).encode("utf-8"),
    file_name=f"ghg_estimate_{state.replace(' ', '_')}.csv",
    mime="text/csv",
)

with st.expander("How it works"):
    st.markdown(
        "- Emissions = electricity (MWh) x CO2e rate (lb/MWh) x 0.000453592 (pounds to tonnes).\n"
        "- Rates: EPA eGRID2023 rev2. Electricity: EPRI (2024), Table 2.\n"
        "- AI part = total x the share you choose.\n"
        "- Subregion change = (subregion result - state result) / state result."
    )
