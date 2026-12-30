# PhonePe Digital Payments Analysis

This project studies digital payments in India from 2018 to 2026, with free data from the payment app PhonePe. It starts with raw data, cleans it, analyses it with Python and SQL, and answers six simple questions with maps, charts and an interactive dashboard.

**Tools:** Python, pandas, NumPy, matplotlib, Plotly, SciPy, SQL (SQLite), Streamlit, Kaggle Notebooks

**Live dashboard:** [nabamit-phonepe-dashboard.streamlit.app](https://nabamit-phonepe-dashboard.streamlit.app)

If the page is asleep, click the button to wake it up. It opens after about a minute.

## Main results

1 lakh crore = 1 trillion rupees.

- **Very fast growth.** Payments grew from **₹1.6 lakh crore in 2018** to **₹155.4 lakh crore in 2025**, or 91.8% each year. Growth is now slower: 19.8% in 2025.
- **Shops lead.** Payments to shops went from **49% to 62%** of all payments. The average payment fell from ₹1,827 (2020) to ₹1,209 (2025).
- **A few places dominate.** Five states have **52.7%** of the value. Bengaluru Urban alone has 5.1%.
- **The North-East grows fastest.** The middle state there grew **29.2%** in 2025, against 18.7% in the rest of India.
- **Shops are missing in some places.** Ladakh has **94 users for each shop**. India has 14.

[![Streamlit dashboard with number cards, charts and insights](images/dashboard.png)](https://nabamit-phonepe-dashboard.streamlit.app)

## Questions

1. How fast did payments grow?
2. How did the mix of payment types change?
3. Which states and districts lead, and which grow fastest?
4. How does the average payment differ by state, and how does it change?
5. Where are there many users but few shops (merchants)?
6. What happened during COVID-19, and is there a season in the data?

## File structure

```
PhonePe_Digital_Payments/
├── README.md                                Main page (you are here)
├── Raw_Data/
│   └── raw_data.md                          Links to the nine raw files and what they contain
├── Clean_Data/
│   ├── clean_data.md                        What the clean files contain
│   ├── phonepe_data_cleaning.ipynb          Cleaning notebook
│   ├── phonepe_state_quarter_clean.csv      States, quarter by quarter
│   ├── phonepe_payment_type_clean.csv       Payment types, by state and quarter
│   └── phonepe_district_quarter_clean.csv   Districts, quarter by quarter
├── Analysis/
│   ├── analyze_data.md                      Tests used and what they showed
│   └── phonepe_data_analysis.ipynb          Analysis notebook
├── SQL/
│   ├── 01_create_tables.sql                 Makes the tables
│   ├── 02_analysis_queries.sql              Answers the questions with SQL
│   ├── run_sql.py                           Runs both SQL files on the clean data
│   └── sql_results.md                       Answers from SQL
├── Dashboard/
│   ├── dashboard.md                         What is in this folder and how to open it
│   ├── phonepe_analysis.ipynb               Full story: explanations, data checks and charts
│   ├── app.py                               Streamlit dashboard: pages, slicers and cards
│   ├── data_tools.py                        Reads the clean data and calculates the numbers
│   ├── charts.py                            Draws the charts of the dashboard
│   ├── style.css                            Colours and cards of the dashboard
│   ├── requirements.txt                     Tools needed for the dashboard
│   ├── images/                              Pictures used in the dashboard
│   ├── india_states.geojson                 State shapes for the maps
│   └── outputs/                             Every chart as PNG and HTML
├── Report/
│   └── phonepe_report.pdf                   Full report
├── images/                                  Charts used on this page
├── .streamlit/config.toml                  Colours and font of the dashboard
└── LICENSE                                  Licence of the code
```

## Step by step

### Step 1. Get the raw data

**Where:** [Raw_Data/raw_data.md](Raw_Data/raw_data.md)

The data comes from [PhonePe Pulse](https://github.com/PhonePe/pulse), the free data that PhonePe publishes. It has nine files about payments, users and merchants. It covers 36 states and union territories, 783 districts and 34 quarters.

### Step 2. Clean the data

**Where:** [Clean_Data/phonepe_data_cleaning.ipynb](Clean_Data/phonepe_data_cleaning.ipynb) | **Details:** [Clean_Data/clean_data.md](Clean_Data/clean_data.md)

| Problem | What was done |
|---|---|
| State and district names with small letters, dashes and extra words | Written normally, so they match the map |
| Three district names are used in two states | State and district are always used together |
| Data in many files | Joined into three easy tables |
| 2026 has only two quarters | Kept, but marked, so yearly growth can skip it |
| Merchant data starts late in 18 states | Left blank. Zero was not written |
| Very few payments in some early rows | Kept, but marked |

The clean totals match the raw data.

### Step 3. Analyse the data

**Where:** [Analysis/phonepe_data_analysis.ipynb](Analysis/phonepe_data_analysis.ipynb) | **Details:** [Analysis/analyze_data.md](Analysis/analyze_data.md)

The analysis looks at one column at a time, then two together, then three or more. Five hypothesis tests check the main results.

### Step 4. Answer the questions with SQL

**Where:** [SQL/02_analysis_queries.sql](SQL/02_analysis_queries.sql) | **Results:** [SQL/sql_results.md](SQL/sql_results.md)

The same questions are answered with SQL. The answers are the same as in Python.

### Step 5. Open the dashboard

**Where:** [Live dashboard](https://nabamit-phonepe-dashboard.streamlit.app) | **Code:** [Dashboard/app.py](Dashboard/app.py) | **Details:** [Dashboard/dashboard.md](Dashboard/dashboard.md)

The dashboard is made with Streamlit, in PhonePe colours. It has five pages: Overview, States, Districts, Users and shops, and COVID and seasons. Slicers change the measure, year, quarter, region and state. Click a state on a chart to filter the page. The notebook [phonepe_analysis.ipynb](Dashboard/phonepe_analysis.ipynb) checks the data and makes every chart.

### Step 6. Read the report

**Where:** [Report/phonepe_report.pdf](Report/phonepe_report.pdf)

The PDF report explains the full project, from raw data to conclusion.

## Results

| Question | Answer |
|---|---|
| 1. How fast did payments grow? | From ₹1.6 to ₹155.4 lakh crore in seven years. The number of payments grew from 1.1 billion to 128.5 billion |
| 2. How did the mix change? | Shops went from 49.3% to 61.9%. Person to person fell from 47.3% to 32.0%. Bills were highest in 2021 (14.9%) |
| 3. Who leads, and who grows fastest? | Maharashtra (11.7%) and Karnataka (11.6%) lead. Meghalaya (42.8%) and Manipur (39.6%) grew fastest in 2025 |
| 4. How does the average payment differ? | Manipur is highest (₹1,719) and Dadra and Nagar Haveli and Daman and Diu is lowest (₹808) |
| 5. Where are shops missing? | Ladakh, Lakshadweep and Sikkim have the most users for each shop. Tamil Nadu needs the most new shops (510,000) to reach the India average |
| 6. What about COVID-19 and seasons? | Value fell 1.9% in the first lockdown, then jumped 47.5%. No clear season was found after removing growth |

### Growth

![Value of payments by year](images/value_by_year.png)

### Payment types

![Share of shop, person to person and bill payments by year](images/payment_types.png)

### Maps

| Value in 2025 | Growth from 2024 to 2025 |
|---|---|
| ![Map of India: value by state](images/map_value.png) | ![Map of India: growth by state](images/map_growth.png) |
| **Average payment in 2025** | **Users for each shop, 2026 Q2** |
| ![Map of India: average payment by state](images/map_average_payment.png) | ![Map of India: users for each merchant](images/map_users_per_merchant.png) |

The map also has a version [with a time slider](https://nabamit.github.io/PhonePe_Digital_Payments/Dashboard/outputs/05_map_over_time.html).

## Conclusion

- **People use PhonePe for smaller payments.** There are many more payments, and the average payment is smaller.
- **The next growth is outside the big markets.** The North-East is small but grows fastest.
- **Shops need two plans.** Small states like Ladakh need local programmes. Large states like Tamil Nadu, Karnataka and Gujarat need the most new shops.
- **Plan for steady growth.** Quarter 4 is the largest quarter mostly because payments grow all the time.

## Limits

- The data shows only PhonePe, not all UPI payments in India.
- Registered users are not the same as active users.
- There is no rupee value for each payment type.
- There is no population data, so payments per person are not compared.
- 2026 has only two quarters.
- The results show links, not causes.

## Run it yourself

1. Install the tools: `pip install pandas numpy matplotlib scipy statsmodels plotly kaleido notebook streamlit`
2. Open and run `Clean_Data/phonepe_data_cleaning.ipynb`. It downloads the raw data by itself and saves the three clean files.
3. Open and run `Analysis/phonepe_data_analysis.ipynb`.
4. Run the SQL: `cd SQL`, then `python run_sql.py`
5. Open and run `Dashboard/phonepe_analysis.ipynb`. It needs Google Chrome to save the PNG charts.
6. Run the dashboard from the main folder: `streamlit run Dashboard/app.py`

## Data source and licence

- **Payment data:** [PhonePe Pulse](https://github.com/PhonePe/pulse), licence [CDLA-Permissive-2.0](https://cdla.dev/permissive-2-0/). The data was cleaned and changed for this project.
- **State borders:** [DataMeet India community](https://github.com/datameet/maps), licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The shapes were made simpler. The maps are only for charts and are not official.

This is a learning project. It is not made or approved by PhonePe.

## Author

**Nabamit Dutta** | [GitHub](https://github.com/Nabamit)
