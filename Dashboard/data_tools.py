"""
Functions that read the clean data and calculate the numbers of the dashboard.
Author: Nabamit Dutta
"""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

DASHBOARD_FOLDER = Path(__file__).parent
CLEAN_FOLDER = DASHBOARD_FOLDER.parent / "Clean_Data"

LAKH_CRORE = 1_000_000_000_000
CRORE = 10_000_000
BILLION = 1_000_000_000
MILLION = 1_000_000

ALL_YEARS = "All"
ALL_QUARTERS = "All"
ALL_REGIONS = "All regions"
ALL_STATES = "All India"


@st.cache_data
def load_data():
    """Read the clean files once and keep them in memory."""
    states = pd.read_csv(CLEAN_FOLDER / "phonepe_state_quarter_clean.csv")
    districts = pd.read_csv(CLEAN_FOLDER / "phonepe_district_quarter_clean.csv")
    with open(DASHBOARD_FOLDER / "india_states.geojson", encoding="utf-8") as file:
        india_map = json.load(file)
    return states, districts, india_map


# ---------- Filters ----------

def filter_time(table, year, quarter):
    """Keep the rows of the chosen year and quarter."""
    if year != ALL_YEARS:
        table = table[table["year"] == year]
    if quarter != ALL_QUARTERS:
        table = table[table["quarter"] == int(quarter[1])]  # "Q2" becomes 2
    return table


def filter_place(table, region, state):
    """Keep the rows of the chosen region and state."""
    if region != ALL_REGIONS:
        table = table[table["region"] == region]
    if state != ALL_STATES:
        table = table[table["state"] == state]
    return table


# ---------- Calculations ----------

def get_newest_quarter(table):
    """Users and merchants are running totals, so we use only the newest quarter."""
    return table[table["period"] == table["period"].max()]


def add_measures(table):
    """Add the measures in easy units."""
    table = table.copy()
    table["value"] = table["amount_rs"] / LAKH_CRORE
    table["count"] = table["transactions"] / BILLION
    table["average"] = table["amount_rs"] / table["transactions"]
    table["users"] = table["registered_users"] / MILLION
    return table


def summarise(table, group_columns):
    """Make one row for each group, for example one row for each state."""
    payments = table.groupby(group_columns)[["amount_rs", "transactions"]].sum()
    newest = get_newest_quarter(table)
    people = newest.groupby(group_columns)[["registered_users", "registered_merchants"]].sum()
    summary = payments.join(people).reset_index()
    return add_measures(summary)


def summarise_periods(table):
    """Make one row for each quarter."""
    columns = ["amount_rs", "transactions", "registered_users", "registered_merchants"]
    summary = table.groupby(["year", "quarter", "period"])[columns].sum().reset_index()
    return add_measures(summary)


def get_totals(table):
    """Calculate the numbers for the cards."""
    newest = get_newest_quarter(table)
    totals = {
        "amount": table["amount_rs"].sum(),
        "transactions": table["transactions"].sum(),
        "users": newest["registered_users"].sum(),
        "merchants": newest["registered_merchants"].sum(),
        "newest_period": table["period"].max(),
    }
    totals["average"] = totals["amount"] / totals["transactions"]
    return totals


def get_year_before(table, year, quarter):
    """Get the same quarters of the year before. For 2026 this is only the first half of 2025."""
    if year == ALL_YEARS or year == 2018:
        return None
    quarters_this_year = filter_time(table, year, quarter)["quarter"].unique()
    before = filter_time(table, year - 1, quarter)
    return before[before["quarter"].isin(quarters_this_year)]


def growth_percent(new_number, old_number):
    """For example, 120 against 100 is 20 percent."""
    return (new_number / old_number - 1) * 100


def get_state_growth(states, year, quarter):
    """Calculate the growth in value of each state against the year before."""
    if year == ALL_YEARS:
        year = 2025  # the newest full year
    before = get_year_before(states, year, quarter)
    if before is None:
        return None
    new_amount = filter_time(states, year, quarter).groupby("state")["amount_rs"].sum()
    old_amount = before.groupby("state")["amount_rs"].sum()
    growth = growth_percent(new_amount, old_amount).reset_index()
    growth.columns = ["state", "growth"]
    return growth


def get_shop_gap(table):
    """Find how many more merchants each state needs to reach the India average."""
    newest = get_newest_quarter(table)
    india_average = newest["registered_users"].sum() / newest["registered_merchants"].sum()

    # A state without merchants would mean dividing by zero, so we leave it out
    newest = newest[newest["registered_merchants"] > 0].copy()
    newest["users_per_merchant"] = newest["registered_users"] / newest["registered_merchants"]
    newest["merchants_needed"] = (
        newest["registered_users"] / india_average - newest["registered_merchants"]
    )
    return newest, india_average


def add_season(periods):
    """Compare each quarter with the average of the quarters around it. 100 is normal."""
    periods = periods.copy()
    average_of_4 = periods["amount_rs"].rolling(window=4).mean()
    centred_average = (average_of_4.shift(-1) + average_of_4.shift(-2)) / 2
    periods["seasonal_index"] = periods["amount_rs"] / centred_average * 100
    return periods


# ---------- Text ----------

def money_text(amount):
    """Write rupees in a short way."""
    if amount >= LAKH_CRORE:
        return f"₹{amount / LAKH_CRORE:,.1f} lakh cr"
    return f"₹{amount / CRORE:,.0f} cr"


def number_text(number):
    """Write a large number in a short way."""
    if number >= BILLION:
        return f"{number / BILLION:,.1f} bn"
    if number >= MILLION:
        return f"{number / MILLION:,.1f} M"
    if number >= 1000:
        return f"{number / 1000:,.0f} k"
    return f"{number:,.0f}"
