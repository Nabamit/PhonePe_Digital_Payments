# SQL results

This page is made by `run_sql.py`. The queries are in [02_analysis_queries.sql](02_analysis_queries.sql).

## Q1. How much was paid each year, and how fast did it grow?

| year | value_lakh_crore | transactions_billion | avg_transaction_value | growth_percent |
|---|---|---|---|---|
| 2018 | 1.6 | 1.1 | 1467 |  |
| 2019 | 6.3 | 4.1 | 1525 | 286.5 |
| 2020 | 14.7 | 8 | 1827 | 133 |
| 2021 | 33.1 | 18.5 | 1793 | 125.8 |
| 2022 | 63 | 38.6 | 1630 | 90.3 |
| 2023 | 94.6 | 64.3 | 1471 | 50.2 |
| 2024 | 129.7 | 99.3 | 1306 | 37.1 |
| 2025 | 155.4 | 128.5 | 1209 | 19.8 |

## Q2. What share of transactions does each payment type have?

| year | p2p_percent | retail_percent | utility_percent |
|---|---|---|---|
| 2018 | 47.3 | 49.3 | 3.5 |
| 2019 | 47.4 | 47.5 | 5.1 |
| 2020 | 43.5 | 45.4 | 11.1 |
| 2021 | 42.1 | 43.1 | 14.9 |
| 2022 | 38 | 52.1 | 9.9 |
| 2023 | 35.4 | 56.4 | 8.2 |
| 2024 | 33.4 | 59.8 | 6.8 |
| 2025 | 32 | 61.9 | 6 |
| 2026 | 31.2 | 63.2 | 5.5 |

## Q3a. Which 10 states had the highest value in 2025?

| state | value_lakh_crore | share_percent |
|---|---|---|
| Maharashtra | 18.25 | 11.7 |
| Karnataka | 17.95 | 11.6 |
| Telangana | 16.92 | 10.9 |
| Andhra Pradesh | 15.26 | 9.8 |
| Uttar Pradesh | 13.57 | 8.7 |
| Rajasthan | 11.42 | 7.3 |
| Bihar | 9.01 | 5.8 |
| Madhya Pradesh | 8.63 | 5.6 |
| West Bengal | 7.91 | 5.1 |
| Odisha | 5.67 | 3.7 |

## Q3b. Which 10 districts had the highest value in 2025?

| district | state | value_lakh_crore |
|---|---|---|
| Bengaluru Urban | Karnataka | 7.92 |
| Pune | Maharashtra | 3.62 |
| Rangareddy | Telangana | 3.5 |
| Medchal Malkajgiri | Telangana | 3.12 |
| Jaipur | Rajasthan | 2.67 |
| Hyderabad | Telangana | 2.34 |
| Visakhapatnam | Andhra Pradesh | 1.33 |
| Nashik | Maharashtra | 1.28 |
| Indore | Madhya Pradesh | 1.18 |
| Gurugram | Haryana | 1.18 |

## Q3c. Which 10 states grew fastest from 2024 to 2025?

| state | region | growth_percent |
|---|---|---|
| Meghalaya | North-East | 42.8 |
| Manipur | North-East | 39.6 |
| Lakshadweep | South | 34.5 |
| Assam | North-East | 30.7 |
| Arunachal Pradesh | North-East | 30.2 |
| Jammu & Kashmir | North | 28.5 |
| Mizoram | North-East | 28.1 |
| Sikkim | North-East | 26 |
| Nagaland | North-East | 24.6 |
| Jharkhand | East | 24.5 |

## Q4. Which 5 states had the highest average transaction value in 2025?

| state | avg_transaction_value |
|---|---|
| Manipur | 1719 |
| Ladakh | 1690 |
| Nagaland | 1479 |
| Andhra Pradesh | 1451 |
| Mizoram | 1396 |

## Q5a. Where are there many users for each merchant? (newest quarter)

| state | registered_users | registered_merchants | users_per_merchant |
|---|---|---|---|
| Ladakh | 250921 | 2676 | 93.8 |
| Lakshadweep | 18419 | 374 | 49.2 |
| Sikkim | 407103 | 9576 | 42.5 |
| Andaman & Nicobar | 220759 | 5789 | 38.1 |
| Meghalaya | 821275 | 21772 | 37.7 |
| Goa | 1347940 | 36404 | 37 |
| Nagaland | 602471 | 19236 | 31.3 |
| Arunachal Pradesh | 951240 | 35125 | 27.1 |
| Manipur | 854036 | 34456 | 24.8 |
| Dadra and Nagar Haveli and Daman and Diu | 685445 | 27992 | 24.5 |

## Q5b. How many more merchants does each state need to reach the India average?

| state | merchant_gap |
|---|---|
| Tamil Nadu | 509992 |
| Karnataka | 437642 |
| Gujarat | 434516 |
| Andhra Pradesh | 413892 |
| Chhattisgarh | 224165 |
| Odisha | 174601 |
| Telangana | 117236 |
| Bihar | 116147 |
| Himachal Pradesh | 101796 |
| Kerala | 70109 |

## Q6. What happened in the COVID-19 quarters?

| period | value_lakh_crore | change_percent |
|---|---|---|
| 2020 Q1 | 2.7 | 19.3 |
| 2020 Q2 | 2.65 | -1.9 |
| 2020 Q3 | 3.91 | 47.5 |
| 2020 Q4 | 5.4 | 38.3 |
| 2021 Q1 | 6.29 | 16.5 |
| 2021 Q2 | 7.48 | 19 |
| 2021 Q3 | 9.22 | 23.3 |
| 2021 Q4 | 10.1 | 9.5 |
