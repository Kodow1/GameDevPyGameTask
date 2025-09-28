-- solution3.hql
-- Snowflake schema (2 dimensions: CUSTOMER, INSURANCE_COMPANY) with time as attributes in FACT
-- Requirements: internal Hive tables, <=5 rows per table

-- Drop tables if exist to ensure clean run
DROP TABLE IF EXISTS dim_customer;
DROP TABLE IF EXISTS dim_insurance_company;
DROP TABLE IF EXISTS fact_loan;

-- Dimension: CUSTOMER (surrogate PK, candidate natural keys)
CREATE TABLE dim_customer (
  customer_sk BIGINT,
  account_number STRING,
  customer_id STRING,
  full_name STRING,
  address STRING
)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

-- Dimension: INSURANCE_COMPANY (surrogate PK, candidate natural key company_id)
CREATE TABLE dim_insurance_company (
  insurance_company_sk BIGINT,
  company_id STRING,
  name STRING,
  address STRING
)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

-- Fact: LOAN (FKs referencing surrogate keys; time stored as attributes)
CREATE TABLE fact_loan (
  loan_id BIGINT,
  customer_sk BIGINT,
  insurance_company_sk BIGINT,
  loan_type STRING,
  amount DECIMAL(18,2),
  interest_rate DECIMAL(5,2),
  insurance_rate DECIMAL(5,2),
  currency STRING,
  when_granted_date DATE,
  when_repaid_date DATE
)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
STORED AS TEXTFILE;

-- Load sample data (<=5 rows each)
LOAD DATA LOCAL INPATH '/workspace/data/dim_customer.csv' OVERWRITE INTO TABLE dim_customer;
LOAD DATA LOCAL INPATH '/workspace/data/dim_insurance_company.csv' OVERWRITE INTO TABLE dim_insurance_company;
LOAD DATA LOCAL INPATH '/workspace/data/fact_loan.csv' OVERWRITE INTO TABLE fact_loan;

-- Verify contents
SELECT * FROM dim_customer;
SELECT * FROM dim_insurance_company;
SELECT * FROM fact_loan;

