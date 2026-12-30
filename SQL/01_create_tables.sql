-- PhonePe Digital Payments: tables
-- Author: Nabamit Dutta
-- Tested with SQLite. The code is standard SQL, so it should need few or no changes
-- in MySQL 8 or PostgreSQL (not tested there).

DROP TABLE IF EXISTS state_quarter;
DROP TABLE IF EXISTS district_quarter;
DROP TABLE IF EXISTS payment_type;

-- One row = one state in one quarter
CREATE TABLE state_quarter (
    state                  VARCHAR(60) NOT NULL,
    region                 VARCHAR(20) NOT NULL,
    year                   INTEGER     NOT NULL,
    quarter                INTEGER     NOT NULL,
    period                 VARCHAR(10) NOT NULL,
    quarter_start          DATE        NOT NULL,
    is_full_year           BOOLEAN     NOT NULL,   -- false for 2026 (only two quarters)
    transactions           BIGINT      NOT NULL,
    amount_rs              DECIMAL(20, 2) NOT NULL,
    avg_transaction_value  DECIMAL(12, 2),
    p2p_transactions       BIGINT,
    retail_transactions    BIGINT,
    utility_transactions   BIGINT,                 -- blank for Lakshadweep, 2018 Q1
    registered_users       BIGINT      NOT NULL,   -- running total
    registered_merchants   BIGINT,                 -- running total, blank in early quarters
    total_went_down        BOOLEAN,
    PRIMARY KEY (state, year, quarter)
);

-- One row = one district in one quarter
CREATE TABLE district_quarter (
    state                  VARCHAR(60) NOT NULL,
    district               VARCHAR(60) NOT NULL,
    region                 VARCHAR(20) NOT NULL,
    year                   INTEGER     NOT NULL,
    quarter                INTEGER     NOT NULL,
    period                 VARCHAR(10) NOT NULL,
    quarter_start          DATE        NOT NULL,
    is_full_year           BOOLEAN     NOT NULL,
    transactions           BIGINT,
    amount_rs              DECIMAL(20, 2),
    avg_transaction_value  DECIMAL(12, 2),
    registered_users       BIGINT      NOT NULL,
    registered_merchants   BIGINT,
    few_transactions       BOOLEAN,
    total_went_down        BOOLEAN,
    PRIMARY KEY (state, district, year, quarter)
);

-- One row = one payment type in one state and quarter
CREATE TABLE payment_type (
    state                  VARCHAR(60) NOT NULL,
    region                 VARCHAR(20) NOT NULL,
    year                   INTEGER     NOT NULL,
    quarter                INTEGER     NOT NULL,
    period                 VARCHAR(10) NOT NULL,
    quarter_start          DATE        NOT NULL,
    is_full_year           BOOLEAN     NOT NULL,
    transaction_type       VARCHAR(10) NOT NULL,   -- P2P, Retail or Utility
    transactions           BIGINT      NOT NULL,
    PRIMARY KEY (state, year, quarter, transaction_type)
);
