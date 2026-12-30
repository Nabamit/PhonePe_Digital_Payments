# Dashboard

This folder tells the full story in one notebook and one interactive Streamlit dashboard.

**[Open the live dashboard](https://nabamit-phonepe-dashboard.streamlit.app)**

If the page is asleep, click the button to wake it up. It opens after about a minute.

[![The Overview page of the dashboard](../images/dashboard.png)](https://nabamit-phonepe-dashboard.streamlit.app)

| File | What it is |
|---|---|
| [app.py](app.py) | The dashboard: pages, slicers and cards |
| [data_tools.py](data_tools.py) | Reads the clean data and calculates the numbers |
| [charts.py](charts.py) | Draws the charts |
| [style.css](style.css) | The colours and the cards |
| [requirements.txt](requirements.txt) | The tools the dashboard needs |
| [images](images) | The logo and the pictures |
| [phonepe_analysis.ipynb](phonepe_analysis.ipynb) | Notebook with explanations, data checks and charts |
| [india_states.geojson](india_states.geojson) | The state shapes for the maps |
| [outputs](outputs) | Every chart as a picture (PNG) and as an interactive page (HTML) |

## How to run it on your computer

Run these two lines in the main project folder:

```
pip install -r Dashboard/requirements.txt
streamlit run Dashboard/app.py
```

### Pages

| Page | What it shows |
|---|---|
| Overview | Payments over time, payment types, top 5 states, top 5 districts and short insights |
| States | Map of India, growth of every state, regions and top 10 states |
| Districts | Up to 40 of the largest districts, the top 10 and their share |
| Users and shops | Map of users for each shop, shops needed, and users and shops over time |
| COVID and seasons | Growth by quarter, share of each quarter, seasonal index and average payment |

The five number cards follow the slicers on every page.

### Slicers

| Slicer | What it does |
|---|---|
| Year | All years or one year. The dashboard opens with 2025, the newest full year |
| Quarter | All quarters or one quarter. 2026 has only Quarters 1 and 2 |
| Region | Shows one of six regions |
| State | Shows one state |
| Measure | Value, transactions, average payment or users. It changes the Overview, States and Districts pages |

**Click to filter:** click a state on a map or on a bar with the text "Click a bar". The page then shows that state. Click it again to see all states. **Clear** goes back to the start.

Move the mouse over a chart to see the exact numbers.

### Good to know

- The time charts always show all years. The points mark the year that you chose.
- Users and shops are running totals. The cards show the newest quarter that you chose, and do not add quarters.
- Growth in 2026 compares the first half of 2026 with the first half of 2025.
- The average payment of a district is shown only when it has at least 1,000 transactions.

## Charts

The HTML links open the live interactive charts.

| No. | Chart | PNG | HTML |
|---|---|---|---|
| 1 | Value of payments by year | [PNG](outputs/01_value_by_year.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/01_value_by_year.html) |
| 2 | Average payment by year | [PNG](outputs/02_average_payment.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/02_average_payment.html) |
| 3 | Share of each payment type | [PNG](outputs/03_payment_types.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/03_payment_types.html) |
| 4 | Map: value by state, 2025 | [PNG](outputs/04_map_value_2025.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/04_map_value_2025.html) |
| 5 | Map over time (with a slider) | Not available | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/05_map_over_time.html) |
| 6 | Top 10 states | [PNG](outputs/06_top_states.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/06_top_states.html) |
| 7 | The 50 largest districts | [PNG](outputs/07_top_districts.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/07_top_districts.html) |
| 8 | Map: growth by state, 2024 to 2025 | [PNG](outputs/08_map_growth.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/08_map_growth.html) |
| 9 | Growth of all 36 states | [PNG](outputs/09_growth_by_state.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/09_growth_by_state.html) |
| 10 | Map: average payment by state | [PNG](outputs/10_map_average_payment.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/10_map_average_payment.html) |
| 11 | Map: users for each merchant | [PNG](outputs/11_map_users_per_merchant.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/11_map_users_per_merchant.html) |
| 12 | Merchants needed to reach the India average | [PNG](outputs/12_merchant_gap.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/12_merchant_gap.html) |
| 13 | Payments around the first lockdown | [PNG](outputs/13_covid.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/13_covid.html) |
| 14 | Seasonal index after removing growth | [PNG](outputs/14_season.png) | [HTML](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/14_season.html) |

## Data checks

The notebook uses `assert` lines. If a rule is broken, the notebook stops.

1. The three files are complete, with 1,224, 26,622 and 3,671 rows.
2. No state and quarter is repeated, and every state has 34 quarters.
3. There are no negative numbers.
4. Districts and payment types add up to the state total in all 1,224 state-quarters.
5. All 36 state names match the map.
6. SQL and Python give the same answers.

## Dashboard tests

The dashboard was tested in Google Chrome:

- The number cards are the same as in pandas for 333 choices of page, year, quarter, region, state and measure.
- The pages, slicers and clicks work, without errors.
- The screen sizes 1366 × 768 (laptop), 1920 × 1080 (large screen) and 390 × 844 (phone) were checked. On a laptop and a large screen, each page fits without scrolling. On a phone, the charts are in one column.

Not tested: the dashboard with a screen reader, or in Safari and Firefox.
