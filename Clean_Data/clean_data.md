# Clean Data

This folder has three clean files and the notebook that makes them.

- **Notebook:** [phonepe_data_cleaning.ipynb](phonepe_data_cleaning.ipynb)
- **Raw data:** [raw_data.md](../Raw_Data/raw_data.md)

## Files

| No. | File | What one row is | Rows | Columns |
|---|---|---|---|---|
| 1 | [phonepe_state_quarter_clean.csv](phonepe_state_quarter_clean.csv) | One state in one quarter | 1,224 | 16 |
| 2 | [phonepe_payment_type_clean.csv](phonepe_payment_type_clean.csv) | One payment type, in one state and one quarter | 3,671 | 9 |
| 3 | [phonepe_district_quarter_clean.csv](phonepe_district_quarter_clean.csv) | One district in one quarter | 26,622 | 15 |

## What was cleaned

| Problem | How many | What was done |
|---|---|---|
| State names with dashes and small letters | 36 names | Written normally, with the same spelling as the map file |
| District names ending in "district" | All 783 | Word removed and capital letters used. Four names with initials (such as NTR) were fixed by hand |
| Same district name in two states | 3 names | State and district are always used together |
| Year and quarter in two columns | All rows | Added `period` and `quarter_start` |
| 2026 has only two quarters | 72 state rows | Kept, and marked with `is_full_year` |
| Merchant data starts late | 18 states (46 rows) | Left blank. Zero was not written |
| No merchant number for a district | 1,885 rows | Left blank |
| No transactions row for a district | 6 rows | Left blank |
| No Utility row | 1 row (Lakshadweep, 2018 Q1) | Left blank |
| Fewer than 100 transactions | 35 district rows | Kept, and marked with `few_transactions` |
| Running totals that go down | 13 state rows, 260 district rows | Kept, and marked with `total_went_down` |
| "Top" files repeat the district files | 3 files | Left out |

There were no empty cells, repeated rows or negative numbers in the raw data. No value was invented.

## Checks

These checks were done with code, here and in the [story notebook](../Dashboard/phonepe_analysis.ipynb). All checks passed.

- The clean totals of transactions, rupees, users and merchants are the same as the raw totals.
- The districts of a state add up to the state total in all 1,224 state-quarters.
- No state, district or payment type is repeated in a quarter.
- Every state has all 34 quarters.
- All 36 state names match the map.

---

## 1. States by quarter

One row is one state in one quarter.

**File:** `phonepe_state_quarter_clean.csv`

**Shape:** 1,224 rows and 16 columns

**First 5 rows**

| `state` | `region` | `year` | `quarter` | `period` | `quarter_start` | `is_full_year` | `transactions` | `amount_rs` | `avg_transaction_value` | `p2p_transactions` | `retail_transactions` | `utility_transactions` | `registered_users` | `registered_merchants` | `total_went_down` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Andaman & Nicobar | South | 2018 | 1 | 2018 Q1 | 2018-01-01 | True | 9089 | 18569126.204451814 | 2043.032919402774 | 2297 | 6656 | 136 | 9292 |  | False |
| Andaman & Nicobar | South | 2018 | 2 | 2018 Q2 | 2018-04-01 | True | 15062 | 35517275.86434877 | 2358.0716946188268 | 4383 | 10462 | 217 | 12739 |  | False |
| Andaman & Nicobar | South | 2018 | 3 | 2018 Q3 | 2018-07-01 | True | 21154 | 67343424.71247175 | 3183.484197431774 | 7608 | 13138 | 408 | 15949 |  | False |
| Andaman & Nicobar | South | 2018 | 4 | 2018 Q4 | 2018-10-01 | True | 31139 | 107983057.5206591 | 3467.7753788066125 | 12260 | 18359 | 520 | 20050 |  | False |
| Andaman & Nicobar | South | 2019 | 1 | 2019 Q1 | 2019-01-01 | True | 40726 | 126352730.02408028 | 3102.507735207982 | 15423 | 24638 | 665 | 24369 | 5 | False |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory | Text | 36 | 0 |
| `region` | North, Central, East, West, South or North-East (added for this project) | Text | 6 | 0 |
| `year` | Year | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4 | Whole number | 4 | 0 |
| `period` | Year and quarter together, for example 2018 Q1 | Text | 34 | 0 |
| `quarter_start` | First day of the quarter | Date | 34 | 0 |
| `is_full_year` | False for 2026, because it has only two quarters | Yes/No | 2 | 0 |
| `transactions` | Number of transactions in the quarter | Whole number | 1,224 | 0 |
| `amount_rs` | Value of the transactions in rupees | Decimal number | 1,224 | 0 |
| `avg_transaction_value` | `amount_rs` divided by `transactions` | Decimal number | 1,224 | 0 |
| `p2p_transactions` | Person to person transactions | Whole number | 1,224 | 0 |
| `retail_transactions` | Transactions to a shop | Whole number | 1,224 | 0 |
| `utility_transactions` | Bills and recharge | Whole number | 1,223 | 1 |
| `registered_users` | Users registered so far (a running total) | Whole number | 1,224 | 0 |
| `registered_merchants` | Merchants registered so far (a running total) | Whole number | 1,117 | 46 |
| `total_went_down` | True when users or merchants are lower than in the quarter before | Yes/No | 2 | 0 |

---

## 2. Payment types

One row is one payment type, in one state and one quarter.

**File:** `phonepe_payment_type_clean.csv`

**Shape:** 3,671 rows and 9 columns

**First 5 rows**

| `state` | `region` | `year` | `quarter` | `period` | `quarter_start` | `is_full_year` | `transaction_type` | `transactions` |
|---|---|---|---|---|---|---|---|---|
| Andaman & Nicobar | South | 2018 | 1 | 2018 Q1 | 2018-01-01 | True | P2P | 2297 |
| Andaman & Nicobar | South | 2018 | 1 | 2018 Q1 | 2018-01-01 | True | Retail | 6656 |
| Andaman & Nicobar | South | 2018 | 1 | 2018 Q1 | 2018-01-01 | True | Utility | 136 |
| Andaman & Nicobar | South | 2018 | 2 | 2018 Q2 | 2018-04-01 | True | P2P | 4383 |
| Andaman & Nicobar | South | 2018 | 2 | 2018 Q2 | 2018-04-01 | True | Retail | 10462 |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory | Text | 36 | 0 |
| `region` | North, Central, East, West, South or North-East (added for this project) | Text | 6 | 0 |
| `year` | Year | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4 | Whole number | 4 | 0 |
| `period` | Year and quarter together, for example 2018 Q1 | Text | 34 | 0 |
| `quarter_start` | First day of the quarter | Date | 34 | 0 |
| `is_full_year` | False for 2026, because it has only two quarters | Yes/No | 2 | 0 |
| `transaction_type` | P2P, Retail or Utility | Text | 3 | 0 |
| `transactions` | Number of transactions in the quarter | Whole number | 3,671 | 0 |

---

## 3. Districts by quarter

One row is one district in one quarter.

**File:** `phonepe_district_quarter_clean.csv`

**Shape:** 26,622 rows and 15 columns

**First 5 rows**

| `state` | `district` | `region` | `year` | `quarter` | `period` | `quarter_start` | `is_full_year` | `transactions` | `amount_rs` | `avg_transaction_value` | `registered_users` | `registered_merchants` | `few_transactions` | `total_went_down` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Andaman & Nicobar | Nicobar | South | 2018 | 1 | 2018 Q1 | 2018-01-01 | True | 696 | 1455284.391934002 | 2090.925850479888 | 484 |  | False | False |
| Andaman & Nicobar | Nicobar | South | 2018 | 2 | 2018 Q2 | 2018-04-01 | True | 1480 | 3781103.3068816382 | 2554.7995316767824 | 688 |  | False | False |
| Andaman & Nicobar | Nicobar | South | 2018 | 3 | 2018 Q3 | 2018-07-01 | True | 1870 | 7560956.959735922 | 4043.292491837391 | 853 |  | False | False |
| Andaman & Nicobar | Nicobar | South | 2018 | 4 | 2018 Q4 | 2018-10-01 | True | 1860 | 8376410.358232589 | 4503.446429157306 | 1037 |  | False | False |
| Andaman & Nicobar | Nicobar | South | 2019 | 1 | 2019 Q1 | 2019-01-01 | True | 1985 | 8745229.692520771 | 4405.657275829104 | 1226 |  | False | False |

**Columns**

| Column | Meaning | Type | Unique values | Missing |
|---|---|---|---|---|
| `state` | State or union territory | Text | 36 | 0 |
| `district` | District. Use it together with `state` | Text | 780 | 0 |
| `region` | North, Central, East, West, South or North-East (added for this project) | Text | 6 | 0 |
| `year` | Year | Whole number | 9 | 0 |
| `quarter` | Quarter, 1 to 4 | Whole number | 4 | 0 |
| `period` | Year and quarter together, for example 2018 Q1 | Text | 34 | 0 |
| `quarter_start` | First day of the quarter | Date | 34 | 0 |
| `is_full_year` | False for 2026, because it has only two quarters | Yes/No | 2 | 0 |
| `transactions` | Number of transactions in the quarter | Whole number | 26,506 | 6 |
| `amount_rs` | Value of the transactions in rupees | Decimal number | 26,616 | 6 |
| `avg_transaction_value` | `amount_rs` divided by `transactions` | Decimal number | 26,616 | 6 |
| `registered_users` | Users registered so far (a running total) | Whole number | 26,011 | 0 |
| `registered_merchants` | Merchants registered so far (a running total) | Whole number | 17,219 | 1,885 |
| `few_transactions` | True when the row has fewer than 100 transactions, so its average is not reliable | Yes/No | 2 | 0 |
| `total_went_down` | True when users or merchants are lower than in the quarter before | Yes/No | 2 | 0 |

---

**Licence:** the data comes from [PhonePe Pulse](https://github.com/PhonePe/pulse) and is shared under [CDLA-Permissive-2.0](https://cdla.dev/permissive-2-0/). It was cleaned and changed for this project.
