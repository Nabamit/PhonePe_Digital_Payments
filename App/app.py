"""
PhonePe Digital Payments: a small Streamlit app
Author: Nabamit Dutta

How to run it (from the main project folder):
    pip install -r App/requirements.txt
    streamlit run App/app.py
"""

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# ---------- Settings ----------

PROJECT_FOLDER = Path(__file__).parent.parent
STATE_FILE = PROJECT_FOLDER / "Clean_Data" / "phonepe_state_quarter_clean.csv"
DISTRICT_FILE = PROJECT_FOLDER / "Clean_Data" / "phonepe_district_quarter_clean.csv"
MAP_FILE = PROJECT_FOLDER / "Dashboard" / "india_states.geojson"

VIOLET = "#6a4ce2"
VIOLET_SCALE = ["#f1eefc", "#cfc5f7", "#a896ef", "#6a4ce2", "#35208f"]

LAKH_CRORE = 1_000_000_000_000
BILLION = 1_000_000_000
MILLION = 1_000_000

# The name the user sees, and the column it uses
MEASURES = {
    "Value (lakh crore ₹)": "value",
    "Transactions (billion)": "transactions_billion",
    "Average payment (₹)": "average_payment",
    "Registered users (million)": "users_million",
}


# ---------- Functions ----------

@st.cache_data
def load_data():
    """Read the clean files once, and keep them in memory."""
    states = pd.read_csv(STATE_FILE)
    districts = pd.read_csv(DISTRICT_FILE)
    with open(MAP_FILE, encoding="utf-8") as file:
        india_map = json.load(file)
    return states, districts, india_map


def add_measures(table):
    """Add the four measures in easy units."""
    table = table.copy()
    table["value"] = table["amount_rs"] / LAKH_CRORE
    table["transactions_billion"] = table["transactions"] / BILLION
    table["average_payment"] = table["amount_rs"] / table["transactions"]
    table["users_million"] = table["registered_users"] / MILLION
    return table


def make_summary(table, group_columns):
    """
    Add up the payments for each group.
    Users are a running total, so we do not add quarters. We take the newest quarter.
    """
    payments = table.groupby(group_columns)[["amount_rs", "transactions"]].sum()

    newest_quarter = table["period"].max()
    newest_rows = table[table["period"] == newest_quarter]
    users = newest_rows.groupby(group_columns)["registered_users"].sum()

    summary = payments.join(users).reset_index()
    return add_measures(summary)


# ---------- Page ----------

st.set_page_config(page_title="PhonePe Digital Payments", page_icon="₹", layout="wide")
st.title("PhonePe Digital Payments")
st.caption("2018 Q1 to 2026 Q2. Only PhonePe, not all UPI.")

states, districts, india_map = load_data()

# ---------- Slicers ----------

st.sidebar.header("Filters")

year_list = sorted(states["year"].unique(), reverse=True)
chosen_year = st.sidebar.selectbox("Year", year_list, index=year_list.index(2025))

quarters_in_year = sorted(states.loc[states["year"] == chosen_year, "quarter"].unique())
chosen_quarter = st.sidebar.selectbox("Quarter", ["All"] + quarters_in_year)

chosen_measure = st.sidebar.radio("Measure", list(MEASURES.keys()))
measure_column = MEASURES[chosen_measure]

state_list = sorted(states["state"].unique())
chosen_state = st.sidebar.selectbox("State", ["All India"] + state_list)

# ---------- Use the slicers ----------

state_rows = states[states["year"] == chosen_year]
district_rows = districts[districts["year"] == chosen_year]

if chosen_quarter != "All":
    state_rows = state_rows[state_rows["quarter"] == chosen_quarter]
    district_rows = district_rows[district_rows["quarter"] == chosen_quarter]

# The map and the state table always show every state
state_summary = make_summary(state_rows, ["state"])

# The cards, the line and the district table use the chosen state
trend_rows = states
if chosen_state != "All India":
    state_rows = state_rows[state_rows["state"] == chosen_state]
    district_rows = district_rows[district_rows["state"] == chosen_state]
    trend_rows = states[states["state"] == chosen_state]

# ---------- Number cards ----------

total_amount = state_rows["amount_rs"].sum()
total_transactions = state_rows["transactions"].sum()
newest_rows = state_rows[state_rows["period"] == state_rows["period"].max()]
total_users = newest_rows["registered_users"].sum()

card_1, card_2, card_3, card_4 = st.columns(4)
card_1.metric("Value (lakh crore)", f"₹{total_amount / LAKH_CRORE:,.2f}")
card_2.metric("Transactions (billion)", f"{total_transactions / BILLION:,.2f}")
card_3.metric("Average payment", f"₹{total_amount / total_transactions:,.0f}")
card_4.metric("Registered users (million)", f"{total_users / MILLION:,.1f}")

# ---------- Map and trend ----------

left, right = st.columns(2)

with left:
    st.subheader("Map of India")
    map_chart = px.choropleth(
        state_summary,
        geojson=india_map,
        locations="state",
        featureidkey="properties.state",
        color=measure_column,
        color_continuous_scale=VIOLET_SCALE,
        labels={measure_column: chosen_measure, "state": "State"},
        projection="mercator",
    )
    map_chart.update_geos(fitbounds="locations", visible=False)
    map_chart.update_traces(marker_line_color="white")
    map_chart.update_layout(margin={"l": 0, "r": 0, "t": 0, "b": 0}, height=480)

    # Put the colour bar under the map, so the map can be bigger
    map_chart.update_coloraxes(colorbar={"orientation": "h", "y": -0.15, "thickness": 12})
    st.plotly_chart(map_chart)

with right:
    st.subheader("Change over time: " + chosen_state)

    trend = trend_rows.groupby("period")[["amount_rs", "transactions", "registered_users"]].sum()
    trend = add_measures(trend.reset_index())

    line_chart = px.line(
        trend,
        x="period",
        y=measure_column,
        labels={"period": "", measure_column: chosen_measure},
    )
    line_chart.update_traces(line_color=VIOLET)
    line_chart.update_yaxes(rangemode="tozero")
    line_chart.update_layout(margin={"l": 0, "r": 0, "t": 10, "b": 0}, height=480)
    st.plotly_chart(line_chart)

# ---------- Top 10 tables ----------

left, right = st.columns(2)

with left:
    st.subheader("Top 10 states")
    top_states = state_summary.sort_values(measure_column, ascending=False).head(10)
    top_states = top_states[["state", measure_column]]
    top_states.columns = ["State", chosen_measure]
    st.dataframe(top_states.round(2), hide_index=True)

with right:
    st.subheader("Top 10 districts: " + chosen_state)
    district_summary = make_summary(district_rows, ["state", "district"])

    # An average of very few payments is not reliable
    district_summary = district_summary[district_summary["transactions"] >= 1000]

    top_districts = district_summary.sort_values(measure_column, ascending=False).head(10)
    top_districts = top_districts[["district", "state", measure_column]]
    top_districts.columns = ["District", "State", chosen_measure]
    st.dataframe(top_districts.round(2), hide_index=True)

st.caption("Data: PhonePe Pulse (CDLA-Permissive-2.0). Map: DataMeet (CC BY 4.0). By Nabamit Dutta.")
