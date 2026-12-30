# Dashboard

This folder tells the full story in one notebook and one interactive dashboard with slicers.

| File | What it is |
|---|---|
| [phonepe_analysis.ipynb](phonepe_analysis.ipynb) | Notebook with explanations, data checks and charts |
| [dashboard.html](dashboard.html) | Interactive dashboard that fits on one screen |
| [dashboard.js](dashboard.js) | The code that draws the charts and runs the slicers |
| [dashboard_data.js](dashboard_data.js) | The numbers behind the dashboard, made by the notebook from the clean data |
| [india_states.geojson](india_states.geojson) | The state shapes for the maps |
| [outputs](outputs) | Every chart as a picture (PNG) and as an interactive page (HTML) |

## How to open the dashboard

**[Open the live dashboard](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/dashboard.html)**

You can also download `dashboard.html`, `dashboard.js` and `dashboard_data.js` into the same folder, and open `dashboard.html` in your browser. You need an internet connection, because the chart library loads from the web.

### Pages

| Page | What it shows |
|---|---|
| Overview | Map, value by quarter, top 10 states, payment types and regions |
| Growth and districts | Growth of every state, the 40 largest districts and the top 10 districts |
| Users and merchants | Map of users for each merchant, merchants needed, and users and merchants over time |
| COVID-19 and seasons | Growth by quarter, share of each quarter, seasonal index and average payment |

The six number cards at the top follow the slicers on every page.

### Slicers

| Slicer | What it does |
|---|---|
| Measure | Value, transactions, average payment or users. It works on the first two pages |
| Year | All years or one year |
| Quarter | All quarters or one quarter. 2026 has only Quarters 1 and 2 |
| Region | Shows one of six regions |
| State | Compares up to four states |

**Click to filter:** click a state on the map, a bar, a district or a year. The other charts change too. Click it again to remove the filter. **Clear all filters** goes back to the start.

Move the mouse over a chart to see the exact numbers.

### Good to know

- Users and merchants are running totals. The cards show the newest quarter that you chose, and do not add quarters.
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
7. The dashboard data has the same totals as the clean data.

## Dashboard tests

The dashboard was tested in Google Chrome:

- Totals for 350 choices of year, quarter and region are the same as in pandas.
- All pages, slicers and clicks work, without errors.
- The screen sizes 1366 × 768 (laptop), 1920 × 1080 (large screen) and 390 × 844 (phone) were checked. On a laptop and a large screen, each page fits without scrolling. On a phone, the charts are in one column.

Not tested: the dashboard with a screen reader, or in Safari and Firefox.
