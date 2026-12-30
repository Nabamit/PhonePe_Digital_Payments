"""
PhonePe Digital Payments: interactive dashboard made with Streamlit
Author: Nabamit Dutta

How to run it (from the main project folder):
    pip install -r Dashboard/requirements.txt
    streamlit run Dashboard/app.py

The files:
    app.py         the pages, the slicers and the cards (this file)
    data_tools.py  reads the clean data and calculates the numbers
    charts.py      draws the charts
    style.css      the colours and the cards
"""

import base64

import streamlit as st

import charts
import data_tools as data
from data_tools import ALL_QUARTERS, ALL_REGIONS, ALL_STATES, ALL_YEARS

IMAGE_FOLDER = data.DASHBOARD_FOLDER / "images"
PAGES = ["Overview", "States", "Districts", "Users and shops", "COVID and seasons"]

# The name the user sees, and the column it uses
MEASURES = {
    "Value": "value",
    "Transactions": "count",
    "Average payment": "average",
    "Users": "users",
}

st.set_page_config(
    page_title="PhonePe Digital Payments",
    page_icon=IMAGE_FOLDER / "icon.png",
    layout="wide",
)
st.html(data.DASHBOARD_FOLDER / "style.css")


# ---------- Small helper functions ----------

@st.cache_data
def read_image(file_name):
    """Turn a picture into text, so that it can be used inside HTML."""
    picture = (IMAGE_FOLDER / file_name).read_bytes()
    return "data:image/png;base64," + base64.b64encode(picture).decode()


def measure_text(row):
    """Write the chosen measure of one row with its unit."""
    if column == "value":
        return data.money_text(row["amount_rs"])
    if column == "count":
        return data.number_text(row["transactions"])
    if column == "average":
        return f"₹{row['average']:,.0f}"
    return data.number_text(row["registered_users"])


def make_texts(table):
    """Write the chosen measure of every row."""
    texts = []
    for _, row in table.iterrows():
        texts.append(measure_text(row))
    return texts


def card_title(title, note=""):
    st.html(f'<div class="card-title">{title} <span>{note}</span></div>')


def show_chart(figure, name, filter_state=False):
    """Show a chart. If filter_state is True, a click on the chart chooses a state."""
    settings = {"displayModeBar": False}
    # A new name for each state makes a fresh chart, without old clicks
    key = f"{name}_{st.session_state.state}"
    if filter_state:
        st.plotly_chart(figure, key=key, height="stretch", config=settings, theme=None,
                        on_select=lambda: choose_clicked_state(key), selection_mode="points")
    else:
        st.plotly_chart(figure, key=key, height="stretch", config=settings, theme=None)


def choose_clicked_state(key):
    """This runs after a click on a chart. It uses the clicked state as a filter."""
    points = st.session_state[key]["selection"]["points"]
    if not points:
        return
    # The map gives the state as "location", the bars give it as "customdata"
    clicked = points[0].get("location") or points[0].get("customdata")
    if isinstance(clicked, list):
        clicked = clicked[0]

    # A second click on the same state goes back to all states
    if clicked == st.session_state.state:
        clicked = ALL_STATES
    st.session_state.state = clicked


def clear_filters():
    """Go back to the start."""
    st.session_state.year = 2025
    st.session_state.quarter = ALL_QUARTERS
    st.session_state.region = ALL_REGIONS
    st.session_state.state = ALL_STATES
    st.session_state.measure = "Value"


# ---------- Data and first values ----------

states, districts, india_map = data.load_data()

if "year" not in st.session_state:
    clear_filters()

# ---------- Top row: logo, pages and slicers ----------

logo_area, page_area, slicer_area = st.columns([1.1, 3.2, 4.5], vertical_alignment="center")

with logo_area:
    st.html(f'<img class="logo" src="{read_image("logo.png")}" alt="PhonePe">')

with page_area:
    page = st.segmented_control(
        "Page", PAGES, default="Overview", key="page", label_visibility="collapsed", required=True)

with slicer_area:
    with st.container(key="slicers"):
        slots = st.columns([0.95, 0.75, 1.25, 1.25, 1.6, 0.65], vertical_alignment="bottom")

        year = slots[0].selectbox("Year", [ALL_YEARS] + list(range(2026, 2017, -1)), key="year")

        # 2026 has only two quarters
        quarter_list = [ALL_QUARTERS, "Q1", "Q2", "Q3", "Q4"]
        if year == 2026:
            quarter_list = [ALL_QUARTERS, "Q1", "Q2"]
        if st.session_state.quarter not in quarter_list:
            st.session_state.quarter = ALL_QUARTERS
        quarter = slots[1].selectbox("Quarter", quarter_list, key="quarter")

        region_list = [ALL_REGIONS] + sorted(states["region"].unique())
        region = slots[2].selectbox("Region", region_list, key="region")

        # Show only the states of the chosen region
        state_list = [ALL_STATES] + sorted(data.filter_place(states, region, ALL_STATES)["state"].unique())
        if st.session_state.state not in state_list:
            st.session_state.state = ALL_STATES
        state = slots[3].selectbox("State", state_list, key="state")

        measure = slots[4].selectbox("Measure", list(MEASURES.keys()), key="measure")
        column = MEASURES[measure]

        slots[5].button("Clear", key="clear", on_click=clear_filters, help="Clear all filters", width="stretch")

# ---------- Use the slicers ----------

all_time_rows = data.filter_time(states, year, quarter)          # every state, chosen time
region_rows = data.filter_place(all_time_rows, region, ALL_STATES)  # chosen region and time
chosen_rows = data.filter_place(all_time_rows, region, state)       # chosen place and time
place_history = data.filter_place(states, region, state)            # chosen place, all years

district_rows = data.filter_place(data.filter_time(districts, year, quarter), region, state)

state_table = data.summarise(region_rows, ["state", "region"])
totals = data.get_totals(chosen_rows)

# Names for the titles
place_name = "India"
if region != ALL_REGIONS:
    place_name = region
if state != ALL_STATES:
    place_name = charts.short_name(state)

time_name = "2018 to 2026 Q2"
if year != ALL_YEARS:
    time_name = str(year)
if quarter != ALL_QUARTERS:
    time_name = quarter + " " + (str(year) if year != ALL_YEARS else "of all years")
elif year == 2026:
    time_name = "2026, first half"


# ---------- Number cards ----------

def growth_note(name):
    """Write the growth against the same time of the year before."""
    before = data.get_year_before(states, year, quarter)
    if before is None:
        return time_name
    old_totals = data.get_totals(data.filter_place(before, region, state))
    if old_totals[name] == 0:
        return time_name
    growth = data.growth_percent(totals[name], old_totals[name])
    style = "up" if growth >= 0 else "down"
    sign = "+" if growth >= 0 else ""
    return f'<span class="{style}">{sign}{growth:.1f}%</span> vs {year - 1}'


def number_card(place, icon, label, value, note, dark=False):
    style = "number-card dark" if dark else "number-card"
    place.html(f"""
        <div class="{style}">
            <div class="number-icon">{icon}</div>
            <div>
                <div class="number-label">{label}</div>
                <div class="number-value">{value}</div>
                <div class="number-note">{note}</div>
            </div>
        </div>""")


def show_number_cards():
    cards = st.columns(5)
    number_card(cards[0], "₹", "Total value", data.money_text(totals["amount"]), growth_note("amount"), dark=True)
    number_card(cards[1], "⇄", "Transactions", data.number_text(totals["transactions"]), growth_note("transactions"))
    number_card(cards[2], "÷", "Average payment", f"₹{totals['average']:,.0f}", growth_note("average"), dark=True)
    number_card(cards[3], icon("group"), "Registered users", data.number_text(totals["users"]),
                "until " + totals["newest_period"])
    if totals["merchants"] > 0:
        shop_note = f"1 shop for {totals['users'] / totals['merchants']:,.1f} users"
        shops = data.number_text(totals["merchants"])
    else:
        shop_note = "not in the data yet"
        shops = "No data"
    number_card(cards[4], icon("storefront"), "Shops (merchants)", shops, shop_note, dark=True)


def icon(name):
    """Use an icon from the Streamlit icon font."""
    return f"<span style=\"font-family:'Material Symbols Rounded';font-weight:400;font-size:23px\">{name}</span>"


# ---------- Insights card ----------

def show_insights(sentences):
    text = ""
    for sentence in sentences:
        text += f"<p>{sentence}</p>"
    with st.container(key="insights"):
        st.html(f'<div class="insights"><h4>Insights</h4>{text}'
                f'<img src="{read_image("growth.png")}" alt=""></div>')


def make_insights():
    """Write short sentences with numbers from the chosen data."""
    sentences = []
    payments = chosen_rows["transactions"].sum()
    shop_share = chosen_rows["retail_transactions"].sum() / payments * 100
    sentences.append(f"Shops receive <b>{shop_share:.1f}%</b> of all payments in {place_name}.")

    if state == ALL_STATES:
        best = state_table.sort_values("amount_rs", ascending=False).iloc[0]
        share = best["amount_rs"] / state_table["amount_rs"].sum() * 100
        sentences.append(f"<b>{best['state']}</b> has the highest value: {share:.1f}% of {place_name}.")
    else:
        share = totals["amount"] / all_time_rows["amount_rs"].sum() * 100
        sentences.append(f"{place_name} has <b>{share:.1f}%</b> of the value in India.")

    district_table = data.summarise(district_rows, ["state", "district"])
    largest = district_table.sort_values("amount_rs", ascending=False).iloc[0]
    sentences.append(f"<b>{largest['district']}</b> is the largest district ({data.money_text(largest['amount_rs'])}).")
    return sentences


# ---------- Page 1: Overview ----------

def show_overview():
    left, right = st.columns([1.15, 3.3])

    with left:
        st.html("""
            <div style="height:92px">
            <div class="headline">Payment insights,<br>powering <b>Bharat</b></div>
            <div class="tagline">How India pays with PhonePe, 2018 to 2026</div>
            </div>""")
        st.html(f'<img class="picture" src="{read_image("phone_and_shop.png")}" alt="A phone and a shop">')

    with right:
        show_number_cards()
        trend_area, type_area = st.columns([1.55, 1])

        with trend_area.container(key="card_top_trend"):
            card_title(f"{measure} over time", f"{place_name}, by quarter{unit_note()}")
            periods = data.summarise_periods(place_history)
            show_chart(charts.area_chart(periods, column, make_texts(periods), year), "trend")

        with type_area.container(key="card_top_types"):
            card_title("Payment types", f"{place_name}, {time_name}")
            numbers = [
                chosen_rows["retail_transactions"].sum(),
                chosen_rows["p2p_transactions"].sum(),
                chosen_rows["utility_transactions"].sum(),
            ]
            names = list(charts.TYPE_COLOURS.keys())
            middle = f"<b>{data.number_text(totals['transactions'])}</b><br>payments"
            show_chart(charts.donut_chart(names, numbers, list(charts.TYPE_COLOURS.values()), middle), "types")

    state_area, district_area, share_area, insight_area = st.columns([1.15, 1.25, 0.8, 1.25])

    with state_area.container(key="card_low_states"):
        card_title("Top 5 states", f"{measure}. Click a bar")
        show_state_bars(5, "top5_states")

    with district_area.container(key="card_low_districts"):
        card_title("Top 5 districts", measure)
        top = get_top_districts(5)
        colours = [charts.DARK, charts.VIOLET, charts.LIGHT, charts.LIGHT, charts.LIGHT]
        names = top["district"].str.replace(" ", "<br>", n=1)
        show_chart(charts.column_chart(names, top[column], make_texts(top), colours, top["district"], bottom=40), "top5districts")

    with share_area.container(key="card_low_share"):
        amounts = state_table.sort_values("amount_rs", ascending=False)["amount_rs"]
        if state == ALL_STATES:
            card_title("Top 5 states", "share of value")
            names = ["Top 5 states", "Others"]
            numbers = [amounts.head(5).sum(), amounts.iloc[5:].sum()]
        else:
            card_title(place_name, "share of value in India")
            names = [place_name, "Others"]
            numbers = [totals["amount"], all_time_rows["amount_rs"].sum() - totals["amount"]]
        percent = numbers[0] / sum(numbers) * 100
        middle = f"<b>{percent:.1f}%</b>"
        show_chart(charts.donut_chart(names, numbers, [charts.DARK, charts.LIGHT], middle, show_names=False), "share")

    with insight_area:
        show_insights(make_insights())


def unit_note():
    """The unit of the numbers on the axis."""
    units = {"value": ", lakh crore ₹", "count": ", billion", "average": ", ₹", "users": ", million"}
    return units[column]


def show_state_bars(how_many, name):
    """Show the top states. The chosen state is dark."""
    top = state_table.sort_values(column, ascending=False).head(how_many)
    names = [charts.short_name(full_name) for full_name in top["state"]]
    show_chart(charts.bar_chart(names, top[column], make_texts(top), list(top["state"]), state), name, filter_state=True)


def get_top_districts(how_many):
    """Find the top districts. An average of very few payments is not reliable, so we leave it out."""
    table = data.summarise(district_rows, ["state", "district"])
    if column == "average":
        table = table[table["transactions"] >= 1000]
    return table.sort_values(column, ascending=False).head(how_many)


# ---------- Page 2: States ----------

def show_states():
    show_number_cards()
    map_area, growth_area, side_area = st.columns([1.35, 1.2, 1])

    with map_area.container(key="card_full_map"):
        card_title(f"{measure} by state", f"{time_name}{unit_note()}. Click a state")
        show_chart(charts.india_map_chart(state_table, india_map, column, make_texts(state_table), state),
                   "map_states", filter_state=True)

    with growth_area.container(key="card_full_growth"):
        growth = data.get_state_growth(states, year, quarter)
        growth_year = 2025 if year == ALL_YEARS else year
        card_title("Growth in value", f"{growth_year - 1} to {growth_year}, %. Click a bar")
        if growth is None:
            st.info("2018 is the first year, so there is no growth to show. Choose another year.")
        else:
            growth = growth[growth["state"].isin(state_table["state"])]
            growth = growth.sort_values("growth", ascending=False)
            names = [charts.short_name(full_name) for full_name in growth["state"]]
            texts = [f"{number:.1f}%" for number in growth["growth"]]
            show_chart(charts.bar_chart(names, growth["growth"], texts, list(growth["state"]), state, text_size=9),
                       "growth_states", filter_state=True)

    with side_area:
        with st.container(key="card_half_region"):
            card_title(f"{measure} by region", time_name)
            region_table = data.summarise(all_time_rows, ["region"]).sort_values(column, ascending=False)
            names = list(region_table["region"])
            show_chart(charts.bar_chart(names, region_table[column], make_texts(region_table), names, region), "regions")
        with st.container(key="card_half_top10"):
            card_title("Top 10 states", f"{measure}. Click a bar")
            show_state_bars(10, "top10_states")


# ---------- Page 3: Districts ----------

def show_districts():
    show_number_cards()
    box_area, bar_area = st.columns([1.5, 1])

    with box_area.container(key="card_full_boxes"):
        # Averages cannot be added up, so the boxes show the value
        box_column = "value" if column == "average" else column
        box_names = {"value": "Value (lakh crore ₹)", "count": "Transactions (billion)", "users": "Users (million)"}
        card_title("Largest districts (up to 40)", f"{box_names[box_column]}, {time_name}. Bigger box = more")
        table = data.summarise(district_rows, ["state", "district"])
        table = table[table[box_column] > 0].sort_values(box_column, ascending=False).head(40)
        show_chart(charts.district_treemap(table, box_column, None), "boxes")

    with bar_area:
        with st.container(key="card_half_bars"):
            top = get_top_districts(10)
            card_title(f"Top 10 districts in {place_name}", measure)
            names = list(top["district"])
            show_chart(charts.bar_chart(names, top[column], make_texts(top), names), "top10districts")
        with st.container(key="card_half_share"):
            amounts = data.summarise(district_rows, ["state", "district"])["amount_rs"].sort_values(ascending=False)
            card_title("Share of the top 10 districts", f"{len(amounts)} districts in {place_name}, by value")
            numbers = [amounts.head(10).sum(), amounts.iloc[10:].sum()]
            show_chart(charts.donut_chart(["Top 10", "Others"], numbers, [charts.DARK, charts.LIGHT]), "districtshare")


# ---------- Page 4: Users and shops ----------

def show_shops():
    show_number_cards()
    map_area, side_area = st.columns([1, 1.35])
    gap_table, india_average = data.get_shop_gap(all_time_rows)
    newest_period = all_time_rows["period"].max()
    gap_table = data.filter_place(gap_table, region, ALL_STATES)

    with map_area.container(key="card_full_shopmap"):
        card_title("Users for each shop", f"{newest_period}. Dark = shops are missing. Darkest: 50 or more")
        if len(gap_table) == 0:
            st.info("There is no shop data for this choice.")
        else:
            texts = [f"{number:,.1f} users for each shop" for number in gap_table["users_per_merchant"]]
            show_chart(charts.india_map_chart(gap_table, india_map, "users_per_merchant", texts, state, highest=50),
                       "shopmap_states", filter_state=True)

    with side_area:
        with st.container(key="card_half_gap"):
            card_title("More shops needed to reach the India average",
                       f"India: {india_average:,.1f} users for each shop. Click a bar")
            needed = gap_table[gap_table["merchants_needed"] > 0]
            needed = needed.sort_values("merchants_needed", ascending=False).head(10)
            if len(needed) == 0:
                st.info("All states here are better than the India average.")
            else:
                names = [charts.short_name(full_name) for full_name in needed["state"]]
                texts = [data.number_text(number) for number in needed["merchants_needed"]]
                show_chart(charts.bar_chart(names, needed["merchants_needed"], texts, list(needed["state"]), state),
                           "gap_states", filter_state=True)

        periods = data.summarise_periods(place_history)
        periods["merchants"] = periods["registered_merchants"] / data.MILLION
        user_area, shop_area = st.columns(2)
        with user_area.container(key="card_half_users"):
            card_title("Registered users", f"{place_name}, million")
            texts = [data.number_text(number) for number in periods["registered_users"]]
            show_chart(charts.area_chart(periods, "users", texts, year), "users")
        with shop_area.container(key="card_half_shops"):
            card_title("Registered shops", f"{place_name}, million")
            texts = [data.number_text(number) for number in periods["registered_merchants"]]
            show_chart(charts.area_chart(periods, "merchants", texts, year), "shops")


# ---------- Page 5: COVID-19 and seasons ----------

def show_seasons():
    show_number_cards()
    periods = data.summarise_periods(place_history)
    periods["growth"] = periods["amount_rs"].pct_change() * 100
    left, right = st.columns([1.35, 1])

    with left:
        with st.container(key="card_half_quarters"):
            card_title("Growth by quarter", f"{place_name}, change in value from the quarter before, %. Orange: first lockdown")
            shown = periods[periods["year"] >= 2019]
            colours = [charts.AMBER if period == "2020 Q2" else charts.VIOLET for period in shown["period"]]
            texts = [f"{number:.0f}" if abs(number) >= 10 else f"{number:.1f}" for number in shown["growth"]]
            figure = charts.column_chart(shown["period"], shown["growth"], texts, colours)
            figure.update_xaxes(tickvals=[f"{number} Q1" for number in range(2019, 2027)],
                                ticktext=[str(number) for number in range(2019, 2027)])
            show_chart(figure, "quarters")

        season_area, average_area = st.columns(2)
        with season_area.container(key="card_half_season"):
            card_title("Seasonal index", "growth removed, 100 = normal")
            with_season = data.add_season(periods)
            five_years = with_season[with_season["year"].between(2021, 2025)]
            index = five_years.groupby("quarter")["seasonal_index"].mean()
            texts = [f"{number:.1f}" for number in index]
            show_chart(charts.column_chart(["Q1", "Q2", "Q3", "Q4"], index, texts, [charts.LIGHT] * 4), "season")
        with average_area.container(key="card_half_average"):
            card_title("Average payment", f"{place_name}, ₹. 2026: first half")
            yearly = data.add_measures(
                place_history.groupby("year")[["amount_rs", "transactions", "registered_users"]].sum().reset_index())
            colours = [charts.DARK if number == year else charts.LIGHT for number in yearly["year"]]
            texts = [f"{number:,.0f}" for number in yearly["average"]]
            show_chart(charts.column_chart(yearly["year"].astype(str), yearly["average"], texts, colours), "average")

    with right:
        with st.container(key="card_half_heat"):
            card_title("Share of each quarter in the year", f"{place_name}, value. Growth is still inside")
            full_years = periods[periods["year"] <= 2025]
            table = full_years.pivot(index="year", columns="quarter", values="amount_rs")
            table = table.div(table.sum(axis=1), axis=0) * 100
            show_chart(charts.heatmap_chart(table), "heat")

        lockdown = periods.set_index("period")["growth"]
        season_change = max(abs(index - 100))
        show_insights([
            f"In the first lockdown (2020 Q2) the value in {place_name} changed by <b>{lockdown['2020 Q2']:+.1f}%</b>.",
            f"In the next quarter it changed by <b>{lockdown['2020 Q3']:+.1f}%</b>.",
            f"After removing growth, every quarter is within <b>{season_change:.1f}%</b> of normal.",
        ])


# ---------- Show the chosen page ----------

if page == "Overview":
    show_overview()
elif page == "States":
    show_states()
elif page == "Districts":
    show_districts()
elif page == "Users and shops":
    show_shops()
else:
    show_seasons()

st.html("""
    <div class="footer">By <a href="https://github.com/Nabamit/PhonePe_Digital_Payments">Nabamit Dutta</a>.
    Data: <a href="https://github.com/PhonePe/pulse">PhonePe Pulse</a> (CDLA-Permissive-2.0), 2018 Q1 to 2026 Q2.
    Map: <a href="https://github.com/datameet/maps">DataMeet</a> (CC BY 4.0).
    Learning project, not made or approved by PhonePe.</div>""")
