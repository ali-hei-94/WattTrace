"""Streamlit app: estimate GHG emissions from data center electricity use.
Run with:  streamlit run app.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

import streamlit as st

from ghgtool.calc import percent_change
from ghgtool.checks import capacity_check, compare_with_studies, national_check
from ghgtool.data import load_electricity
from ghgtool.estimate import STATE_SUBREGION
from ghgtool.results import MT, results_table


st.set_page_config(page_title="WattTrace", layout="centered")
st.title("WattTrace")
st.caption("From data center electricity to greenhouse gas emissions")
st.write(
    "Estimate the greenhouse gas emissions (CO2e) from the electricity "
    "that data centers use in a U.S. state. This is a location-based estimate "
    "(GHG Protocol, Scope 2). All numbers are estimates, not measurements."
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
    st.caption("This share is an assumption. EPRI (2024) says 10-20%. EPRI (2026) says 15-25%.")

# ---- Calculation ----
table = results_table(state, ai_percent / 100, mwh)
rows = table.to_dict("records")
case_cols = [c for c in table.columns if c.startswith("AI ") and c != "AI part (Mt CO2e)"]

# ---- Results ----
st.subheader(f"Result for {state}")
first = rows[0]
col1, col2 = st.columns(2)
col1.metric("Total emissions", f"{first['Total (Mt CO2e)']:.2f} Mt CO2e")
col2.metric(f"AI part ({ai_percent}%)", f"{first['AI part (Mt CO2e)']:.2f} Mt CO2e")
st.caption("Mt = million metric tonnes. Numbers above use the state rate.")

main_cols = ["Method", "Electricity (MWh)", "Rate (lb CO2e/MWh)", "Total (Mt CO2e)", "AI part (Mt CO2e)"]
st.dataframe(
    table[main_cols].style.format({
        "Electricity (MWh)": "{:,.0f}",
        "Rate (lb CO2e/MWh)": "{:.1f}",
        "Total (Mt CO2e)": "{:.2f}",
        "AI part (Mt CO2e)": "{:.2f}",
    }),
    hide_index=True,
)

st.markdown("**AI part in three cases (Mt CO2e)**")
cases = table[["Method"] + case_cols].rename(columns={
    c: c.replace("AI ", "").replace(" (Mt CO2e)", "").capitalize() for c in case_cols
})
st.dataframe(cases.style.format({c: "{:.2f}" for c in cases.columns if c != "Method"}), hide_index=True)
st.caption(
    "The AI share is an assumption, not a measured number. "
    "The three cases follow EPRI (2024): AI uses about 10-20% of data center electricity."
)

if len(rows) == 2:
    change = percent_change(rows[0]["Total (Mt CO2e)"], rows[1]["Total (Mt CO2e)"])
    st.write(f"**Change with the subregion rate: {change:+.1f}%**")
    st.bar_chart(table.set_index("Method")[["Total (Mt CO2e)"]], x_label="", y_label="Mt CO2e", color="#555555", horizontal=True)
else:
    st.info(f"The subregion rate is only set for {', '.join(STATE_SUBREGION)} for now.")

# ---- Compare with other studies ----
st.subheader("Compare with other studies")
compare = compare_with_studies(state, first["Electricity (MWh)"], first["Total (Mt CO2e)"] * MT)
if compare.empty:
    st.info(f"No numbers from other studies for {state} yet.")
else:
    short = compare.rename(columns={
        "Their emissions (Mt)": "Theirs (Mt)",
        "My emissions (Mt)": "Mine (Mt)",
        "Mine / theirs": "Ratio",
        "Electricity: mine / theirs": "Electricity ratio",
        "Rate: mine / theirs": "Rate ratio",
        "Main reason": "Reason",
    })
    short["Reason"] = short["Reason"].map({"Mostly electricity": "Electricity", "Mostly emission rate": "Rate"})
    st.dataframe(
        short[["Study", "Period", "Theirs (Mt)", "Mine (Mt)", "Ratio", "Electricity ratio", "Rate ratio", "Reason"]]
        .style.format({c: "{:.2f}" for c in ["Theirs (Mt)", "Mine (Mt)", "Ratio", "Electricity ratio", "Rate ratio"]}),
        hide_index=True,
    )
    st.caption(
        "Ratio = mine / theirs = electricity ratio x rate ratio. "
        "A value below 1 means my number is lower. Guidi et al. use the power plants of the whole "
        "balancing authority (for Virginia: PJM) and estimate electricity from capacity. "
        "Maji et al. use life-cycle grid rates. Both studies use higher rates than eGRID state rates."
    )

with st.expander("Checks of the data"):
    nat = national_check()
    cap = capacity_check()
    st.markdown(
        f"- **U.S. total:** 176 TWh x eGRID U.S. rate = **{nat['simple_mt']:.1f} Mt**. "
        f"LBNL (2024) gives {nat['lbnl_mt']:.0f} Mt (ratio {nat['ratio_to_lbnl']:.2f}). "
        f"With the LBNL average rate (0.34 kg/kWh) it is {nat['lbnl_intensity_mt']:.1f} Mt "
        f"(ratio {nat['ratio_to_lbnl_intensity']:.2f}).\n"
        f"- **Virginia capacity:** EPRI electricity is **{cap['share']:.0%}** of full load of the "
        f"5,050 MW that JLARC (2024) reports. {'OK: below 100%.' if cap['ok'] else 'Problem: above 100%.'}"
    )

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
