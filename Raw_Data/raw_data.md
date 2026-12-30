# Raw Data

This project uses nine CSV files made from **PhonePe Pulse**, the free data that PhonePe publishes. The files are not copied here. This page gives the links and explains each file.

- **Original source:** [PhonePe Pulse on GitHub](https://github.com/PhonePe/pulse) (thousands of small JSON files)
- **Period:** 2018 Quarter 1 to 2026 Quarter 2 (34 quarters)
- **Places:** 36 states and union territories, 783 districts
- **Licence:** [CDLA-Permissive-2.0](https://cdla.dev/permissive-2-0/)

**How the CSV files were made:** the script [flatten_pulse.py](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/scripts/flatten_pulse.py) reads the JSON files and writes the nine CSV files. The script was run again on the official source for this project. All nine files were the same up to 2026 Quarter 2. The source now also has 2026 Quarter 3, but this project stops at Quarter 2.

## Links to the data

The links open an earlier version of this repository, where the raw files are stored.

| No. | Dataset | Rows | Columns | See it | Get it |
|---|---|---|---|---|---|
| 1 | Transactions by state and payment type | 3,671 | 5 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/aggregated_transaction.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/aggregated_transaction.csv) |
| 2 | Users by state | 1,224 | 4 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/aggregated_user.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/aggregated_user.csv) |
| 3 | Merchants by state | 1,178 | 4 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/aggregated_merchant.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/aggregated_merchant.csv) |
| 4 | Transactions by district | 26,616 | 6 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/map_transaction.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/map_transaction.csv) |
| 5 | Users by district | 26,622 | 5 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/map_user.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/map_user.csv) |
| 6 | Merchants by district | 24,737 | 5 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/map_merchant.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/map_merchant.csv) |
| 7 | Top 10 districts by transactions | 10,200 | 6 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/top_transaction.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/top_transaction.csv) |
| 8 | Top 10 districts by users | 10,200 | 6 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/top_user.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/top_user.csv) |
| 9 | Top 10 districts by merchants | 9,732 | 6 | [View](https://github.com/Nabamit/PhonePe_Digital_Payments/blob/9c9fbef/data/top_merchant.csv) | [Download](https://raw.githubusercontent.com/Nabamit/PhonePe_Digital_Payments/9c9fbef/data/top_merchant.csv) |

**Good to know**

- No file has empty cells or repeated rows. But some rows are missing completely, for example the late merchant data.
- The state files have no rupee amount. The rupee value of a state is the sum of its districts.
- Three district names (Bilaspur, Hamirpur and Pratapgarh) are used in two states each. So there are 780 names but 783 districts.
- The three "top" files repeat rows from the district files. They are not used in the clean data.

---

## 1. Transactions by state and payment type

How many payments each state made, for each payment type.

**File:** `aggregated_transaction.csv`

**Shape:** 3,671 rows and 5 columns

**First 5 rows**

| `state` | `year` | `quarter` | `transaction_type` | `count` |
|---|---|---|---|---|
| andaman-&-nicobar-islands | 2018 | 1 | P2P | 2297 |
| andaman-&-nicobar-islands | 2018 | 1 | Retail | 6656 |
| andaman-&-nicobar-islands | 2018 | 1 | Utility | 136 |
| andaman-&-nicobar-islands | 2018 | 2 | P2P | 4383 |
| andaman-&-nicobar-islands | 2018 | 2 | Retail | 10462 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `transaction_type` | P2P (person to person), Retail (to a shop) or Utility (bills and recharge) | Text | 3 | 0 |
| `count` | Number of transactions in the quarter | Whole number | 3,671 | 0 |

---

## 2. Users by state

Registered PhonePe users in each state.

**File:** `aggregated_user.csv`

**Shape:** 1,224 rows and 4 columns

**First 5 rows**

| `state` | `year` | `quarter` | `registered_count` |
|---|---|---|---|
| andaman-&-nicobar-islands | 2018 | 1 | 9292 |
| andaman-&-nicobar-islands | 2018 | 2 | 12739 |
| andaman-&-nicobar-islands | 2018 | 3 | 15949 |
| andaman-&-nicobar-islands | 2018 | 4 | 20050 |
| andaman-&-nicobar-islands | 2019 | 1 | 24369 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `registered_count` | Users registered so far (a running total) | Whole number | 1,224 | 0 |

---

## 3. Merchants by state

Registered merchants (shops) in each state. 46 state-quarters are not in the file, because 18 states start late.

**File:** `aggregated_merchant.csv`

**Shape:** 1,178 rows and 4 columns

**First 5 rows**

| `state` | `year` | `quarter` | `registered_count` |
|---|---|---|---|
| andaman-&-nicobar-islands | 2019 | 1 | 5 |
| andaman-&-nicobar-islands | 2019 | 2 | 9 |
| andaman-&-nicobar-islands | 2019 | 3 | 22 |
| andaman-&-nicobar-islands | 2019 | 4 | 34 |
| andaman-&-nicobar-islands | 2020 | 1 | 55 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `registered_count` | Merchants registered so far (a running total) | Whole number | 1,117 | 0 |

---

## 4. Transactions by district

Payments and rupee value for each district. This is the only file with rupees.

**File:** `map_transaction.csv`

**Shape:** 26,616 rows and 6 columns

**First 5 rows**

| `state` | `year` | `quarter` | `district` | `count` | `amount` |
|---|---|---|---|---|---|
| andaman-&-nicobar-islands | 2018 | 1 | nicobar district | 696 | 1455284.391934002 |
| andaman-&-nicobar-islands | 2018 | 1 | north and middle andaman district | 537 | 1150313.2852460896 |
| andaman-&-nicobar-islands | 2018 | 1 | south andaman district | 7856 | 15963528.527271725 |
| andaman-&-nicobar-islands | 2018 | 2 | north and middle andaman district | 1077 | 1601668.6821066425 |
| andaman-&-nicobar-islands | 2018 | 2 | south andaman district | 12505 | 30134503.87536049 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `district` | District name in small letters | Text | 780 | 0 |
| `count` | Number of transactions in the quarter | Whole number | 26,506 | 0 |
| `amount` | Value of the transactions in rupees | Decimal number | 26,616 | 0 |

---

## 5. Users by district

Registered users in each district.

**File:** `map_user.csv`

**Shape:** 26,622 rows and 5 columns

**First 5 rows**

| `state` | `year` | `quarter` | `district` | `registered_count` |
|---|---|---|---|---|
| andaman-&-nicobar-islands | 2018 | 1 | north and middle andaman district | 879 |
| andaman-&-nicobar-islands | 2018 | 1 | south andaman district | 7929 |
| andaman-&-nicobar-islands | 2018 | 1 | nicobar district | 484 |
| andaman-&-nicobar-islands | 2018 | 2 | nicobar district | 688 |
| andaman-&-nicobar-islands | 2018 | 2 | north and middle andaman district | 1191 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `district` | District name in small letters | Text | 780 | 0 |
| `registered_count` | Users registered so far (a running total) | Whole number | 26,011 | 0 |

---

## 6. Merchants by district

Registered merchants in each district.

**File:** `map_merchant.csv`

**Shape:** 24,737 rows and 5 columns

**First 5 rows**

| `state` | `year` | `quarter` | `district` | `registered_count` |
|---|---|---|---|---|
| andaman-&-nicobar-islands | 2019 | 1 | north and middle andaman district | 2 |
| andaman-&-nicobar-islands | 2019 | 1 | south andaman district | 3 |
| andaman-&-nicobar-islands | 2019 | 2 | nicobar district | 1 |
| andaman-&-nicobar-islands | 2019 | 2 | north and middle andaman district | 3 |
| andaman-&-nicobar-islands | 2019 | 2 | south andaman district | 5 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `district` | District name in small letters | Text | 780 | 0 |
| `registered_count` | Merchants registered so far (a running total) | Whole number | 17,219 | 0 |

---

## 7. Top 10 districts by transactions

The ten districts with the most transactions in each state and quarter.

**File:** `top_transaction.csv`

**Shape:** 10,200 rows and 6 columns

**First 5 rows**

| `state` | `year` | `quarter` | `level` | `entity` | `count` |
|---|---|---|---|---|---|
| andaman-&-nicobar-islands | 2018 | 1 | district | south andaman district | 7856 |
| andaman-&-nicobar-islands | 2018 | 1 | district | nicobar district | 696 |
| andaman-&-nicobar-islands | 2018 | 1 | district | north and middle andaman district | 537 |
| andaman-&-nicobar-islands | 2018 | 2 | district | south andaman district | 12505 |
| andaman-&-nicobar-islands | 2018 | 2 | district | nicobar district | 1480 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `level` | Always `district`: the kind of place in this file | Text | 1 | 0 |
| `entity` | District name in small letters | Text | 396 | 0 |
| `count` | Number of transactions in the quarter | Whole number | 10,187 | 0 |

---

## 8. Top 10 districts by users

The ten districts with the most users in each state and quarter.

**File:** `top_user.csv`

**Shape:** 10,200 rows and 6 columns

**First 5 rows**

| `state` | `year` | `quarter` | `level` | `entity` | `registered_count` |
|---|---|---|---|---|---|
| andaman-&-nicobar-islands | 2018 | 1 | district | south andaman district | 7929 |
| andaman-&-nicobar-islands | 2018 | 1 | district | north and middle andaman district | 879 |
| andaman-&-nicobar-islands | 2018 | 1 | district | nicobar district | 484 |
| andaman-&-nicobar-islands | 2018 | 2 | district | south andaman district | 10860 |
| andaman-&-nicobar-islands | 2018 | 2 | district | north and middle andaman district | 1191 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `level` | Always `district`: the kind of place in this file | Text | 1 | 0 |
| `entity` | District name in small letters | Text | 324 | 0 |
| `registered_count` | Users registered so far (a running total) | Whole number | 10,113 | 0 |

---

## 9. Top 10 districts by merchants

The ten districts with the most merchants in each state and quarter.

**File:** `top_merchant.csv`

**Shape:** 9,732 rows and 6 columns

**First 5 rows**

| `state` | `year` | `quarter` | `level` | `entity` | `registered_count` |
|---|---|---|---|---|---|
| andaman-&-nicobar-islands | 2019 | 1 | district | south andaman district | 3 |
| andaman-&-nicobar-islands | 2019 | 1 | district | north and middle andaman district | 2 |
| andaman-&-nicobar-islands | 2019 | 2 | district | south andaman district | 5 |
| andaman-&-nicobar-islands | 2019 | 2 | district | north and middle andaman district | 3 |
| andaman-&-nicobar-islands | 2019 | 2 | district | nicobar district | 1 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory, with small letters and dashes | Text | 36 | 0 |
| `year` | Year, 2018 to 2026 | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4. 2026 has only 1 and 2 | Whole number | 4 | 0 |
| `level` | Always `district`: the kind of place in this file | Text | 1 | 0 |
| `entity` | District name in small letters | Text | 498 | 0 |
| `registered_count` | Merchants registered so far (a running total) | Whole number | 7,451 | 0 |

---

## Map file

The maps use state borders from [DataMeet](https://github.com/datameet/maps), licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), made by the DataMeet India community. The borders were made simpler for this project, so the file is small ([india_states.geojson](../Dashboard/india_states.geojson)). The map is only for charts. It is not an official map of borders.
