-- PhonePe Digital Payments: questions answered with SQL
-- Author: Nabamit Dutta
-- 1 lakh crore = 1,000,000,000,000 rupees

-- Q1. How much was paid each year, and how fast did it grow?
WITH yearly AS (
    SELECT
        year,
        SUM(amount_rs) / 1000000000000.0 AS value_lakh_crore,
        SUM(transactions) / 1000000000.0 AS transactions_billion,
        SUM(amount_rs) / SUM(transactions) AS avg_transaction_value
    FROM state_quarter
    WHERE year <= 2025
    GROUP BY year
)
SELECT
    year,
    ROUND(value_lakh_crore, 1) AS value_lakh_crore,
    ROUND(transactions_billion, 1) AS transactions_billion,
    ROUND(avg_transaction_value, 0) AS avg_transaction_value,
    ROUND((value_lakh_crore / LAG(value_lakh_crore) OVER (ORDER BY year) - 1) * 100, 1) AS growth_percent
FROM yearly
ORDER BY year;

-- Q2. What share of transactions does each payment type have?
SELECT
    year,
    ROUND(100.0 * SUM(CASE WHEN transaction_type = 'P2P' THEN transactions ELSE 0 END) / SUM(transactions), 1) AS p2p_percent,
    ROUND(100.0 * SUM(CASE WHEN transaction_type = 'Retail' THEN transactions ELSE 0 END) / SUM(transactions), 1) AS retail_percent,
    ROUND(100.0 * SUM(CASE WHEN transaction_type = 'Utility' THEN transactions ELSE 0 END) / SUM(transactions), 1) AS utility_percent
FROM payment_type
GROUP BY year
ORDER BY year;

-- Q3a. Which 10 states had the highest value in 2025?
SELECT
    state,
    ROUND(SUM(amount_rs) / 1000000000000.0, 2) AS value_lakh_crore,
    ROUND(100.0 * SUM(amount_rs) / (SELECT SUM(amount_rs) FROM state_quarter WHERE year = 2025), 1) AS share_percent
FROM state_quarter
WHERE year = 2025
GROUP BY state
ORDER BY SUM(amount_rs) DESC
LIMIT 10;

-- Q3b. Which 10 districts had the highest value in 2025?
SELECT
    district,
    state,
    ROUND(SUM(amount_rs) / 1000000000000.0, 2) AS value_lakh_crore
FROM district_quarter
WHERE year = 2025
GROUP BY state, district
ORDER BY SUM(amount_rs) DESC
LIMIT 10;

-- Q3c. Which 10 states grew fastest from 2024 to 2025?
WITH two_years AS (
    SELECT
        state,
        region,
        SUM(CASE WHEN year = 2024 THEN amount_rs ELSE 0 END) AS value_2024,
        SUM(CASE WHEN year = 2025 THEN amount_rs ELSE 0 END) AS value_2025
    FROM state_quarter
    GROUP BY state, region
)
SELECT
    state,
    region,
    ROUND((value_2025 / value_2024 - 1) * 100, 1) AS growth_percent
FROM two_years
ORDER BY value_2025 / value_2024 DESC
LIMIT 10;

-- Q4. Which 5 states had the highest average transaction value in 2025?
SELECT
    state,
    ROUND(SUM(amount_rs) / SUM(transactions), 0) AS avg_transaction_value
FROM state_quarter
WHERE year = 2025
GROUP BY state
ORDER BY SUM(amount_rs) / SUM(transactions) DESC
LIMIT 5;

-- Q5a. Where are there many users for each merchant? (newest quarter)
SELECT
    state,
    registered_users,
    registered_merchants,
    ROUND(1.0 * registered_users / registered_merchants, 1) AS users_per_merchant
FROM state_quarter
WHERE period = '2026 Q2'
ORDER BY 1.0 * registered_users / registered_merchants DESC
LIMIT 10;

-- Q5b. How many more merchants does each state need to reach the India average?
WITH india AS (
    SELECT 1.0 * SUM(registered_users) / SUM(registered_merchants) AS users_per_merchant
    FROM state_quarter
    WHERE period = '2026 Q2'
)
SELECT
    s.state,
    ROUND(s.registered_users / india.users_per_merchant - s.registered_merchants, 0) AS merchant_gap
FROM state_quarter AS s
CROSS JOIN india
WHERE s.period = '2026 Q2'
ORDER BY merchant_gap DESC
LIMIT 10;

-- Q6. What happened in the COVID-19 quarters?
WITH quarterly AS (
    SELECT period, year, SUM(amount_rs) / 1000000000000.0 AS value_lakh_crore
    FROM state_quarter
    GROUP BY period, year
),
with_change AS (
    SELECT
        period,
        year,
        value_lakh_crore,
        (value_lakh_crore / LAG(value_lakh_crore) OVER (ORDER BY period) - 1) * 100 AS change_percent
    FROM quarterly
)
SELECT
    period,
    ROUND(value_lakh_crore, 2) AS value_lakh_crore,
    ROUND(change_percent, 1) AS change_percent
FROM with_change
WHERE year IN (2020, 2021)
ORDER BY period;
