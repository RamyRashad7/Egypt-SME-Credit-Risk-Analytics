# Egypt SME Data Warehouse — The Hidden Credit Risk

<p align="center">
  <strong>An End-to-End Data Analytics & Credit Risk Intelligence Project</strong>
  <br>
  SQL Server · Python · Power BI · Tableau
</p>

---

## Project Overview

This project explores credit risk within a synthetic portfolio of Egyptian Small and Medium-sized Enterprises (SMEs).

It demonstrates an end-to-end analytics workflow, transforming raw lending data into a structured data warehouse and interactive business intelligence dashboards.

The project investigates a critical question:

**Does the reported loan status accurately reflect the actual repayment behaviour and credit risk of the portfolio?**

By comparing reported loan statuses with repayment performance, the analysis identifies potential hidden delinquency that may not be visible through conventional status-based reporting.

> **Data Disclaimer:** All data used in this project is synthetic and created for analytical and educational purposes. The results do not represent actual Egyptian banking or lending-market statistics.

## Business Challenge

Financial institutions may underestimate credit risk when loan classifications are not updated in line with actual repayment behaviour.

A loan may still be labelled Active, Rescheduled, or Restructured even when its repayment obligations are significantly overdue.

This project addresses that challenge by:

- Analysing repayment behaviour and outstanding balances.
- Identifying loans more than 90 days past due (90+ DPD).
- Comparing reported default classifications with behavioural delinquency.
- Highlighting loans that may require further credit-risk investigation.
- Building dashboards to support portfolio monitoring and decision-making.

## Key Portfolio Insights

The analysis covers 2,000 synthetic Egyptian SMEs over the period from July 2023 to June 2026.

| Metric | Result |
|---|---:|
| Companies | 2,000 |
| Loans | 1,601 |
| Total Disbursed | EGP 919.6M |
| Outstanding Balance (EAD) | EGP 193.9M |
| Reported Status-Based Default Rate | 3.72% |
| Behavioural 90+ DPD Rate | 6.18% |
| Loans at 90+ DPD | 146 |
| 90+ DPD Loans Labelled Active / Rescheduled / Restructured | 42 |

### Main Finding

The behavioural 90+ DPD default rate is **6.18%**, compared with a reported status-based default rate of **3.72%**.

This represents a difference of **2.46 percentage points**.

The analysis also identifies 42 loans that are more than 90 days past due but are still classified as Active, Rescheduled, or Restructured.

These cases highlight the importance of monitoring actual repayment behaviour rather than relying exclusively on loan-status classifications.

*Rates are calculated by disbursed value, as defined in the project analysis.*

---

## Project Workflow

1. **Data Preparation** — Cleaning, deduplication, standardisation, date parsing, and data-quality checks.
2. **Data Warehousing** — Designing a SQL Server Star Schema to organise lending and repayment data.
3. **Data Analysis** — Using Python to investigate repayment behaviour, delinquency, portfolio segments, and risk indicators.
4. **Business Intelligence** — Developing interactive Power BI and Tableau dashboards.
5. **Validation** — Comparing portfolio metrics and investigating inconsistencies in reported loan statuses.

## Data Warehouse Architecture

The documented warehouse follows a **Star Schema** design.

### Fact Tables

- `FactLoans`
- `FactRepayments`
- `FactMonthlyFinancials`
- `FactTransactions`

### Dimension Tables

- `DimCompany`
- `DimDate`
- `DimLoan`
- `DimTransactionType`

Shared dimensions support analysis across different business processes. The repayment fact table uses separate date roles for due dates and payment dates.

![Star Schema Architecture](Documentation/Star_Schema.png)

---

# Dashboards & Visual Analytics

## Power BI

The Power BI report is designed to provide a comprehensive view of the credit portfolio, covering executive performance, credit risk, decision support, and early-warning indicators.

### 1. Home Dashboard

![Power BI - Home](Screenshots/PowerBI/1_Home.png.png)

### 2. Executive Dashboard

![Power BI - Executive](Screenshots/PowerBI/2_Executive.png)

### 3. Risk Analysis Dashboard

![Power BI - Risk Analysis](Screenshots/PowerBI/3_Risk_Analysis.png)

### 4. Credit Decision Dashboard

![Power BI - Credit Decision](Screenshots/PowerBI/4_Credit_Decision.png)

### 5. Early Warning Dashboard

![Power BI - Early Warning](Screenshots/PowerBI/5_Early_Warning.png)

### 6. Customer Behaviour Dashboard

![Power BI - Customer Behaviour](Screenshots/PowerBI/6_Customer_Behaviour.png)

---

## Tableau

The Tableau dashboards provide additional analytical perspectives on portfolio composition, customer behaviour, credit variables, and early-warning signals.

### 1. Portfolio Structure & Cohorts

![Tableau - Portfolio Structure](Screenshots/Tableau/1_Portfolio_Structure.png)

### 2. Customer 360 — Value & Behaviour

![Tableau - Customer 360](Screenshots/Tableau/2_Customer_360.png)

### 3. Credit Variables, Seasonality & Geography

![Tableau - Credit Variables](Screenshots/Tableau/3_Credit_Variables.png)

### 4. Early Warning & Transaction Behaviour

![Tableau - Early Warning](Screenshots/Tableau/4_Early_Warning.png)

**Tableau Packaged Workbook:**  
[Open SME Credit Portfolio Workbook](Tableau/SME_Credit_Portfolio.twbx)

---

## Technology Stack

| Technology | Purpose |
|---|---|
| SQL Server | Data warehousing and SQL-based validation |
| T-SQL | Queries and portfolio-level analysis |
| Python | Data cleaning, analysis, and validation |
| Pandas & NumPy | Data manipulation and numerical analysis |
| SciPy | Statistical analysis |
| Matplotlib | Data visualisation |
| Power BI | Interactive dashboards and DAX measures |
| Tableau | Business intelligence and visual analytics |
| Git & GitHub | Version control and project documentation |

## Repository Structure

```text
Egypt-SME-Credit-Risk-Analytics/
│
├── Analysis/
│   ├── analysis.py
│   ├── charts.py
│   ├── clean.py
│   ├── diagrams.py
│   └── output/
│       ├── charts/
│       ├── results.json
│       └── analytical CSV outputs
│
├── Documentation/
│   ├── Project_Description.pdf
│   ├── Project_Documentation.pdf
│   └── Star_Schema.png
│
├── SQL/
│   ├── 01_Default_Reconciliation.sql
│   ├── 02_Stale_Status_Loans.sql
│   └── 03_Outstanding_Balance_EAD.sql
│
├── Screenshots/
│   ├── PowerBI/
│   └── Tableau/
│
├── Tableau/
│   └── SME_Credit_Portfolio.twbx
│
├── .gitignore
└── README.md
```

## SQL Validation Scripts

Three SQL validation scripts are included:

1. `01_Default_Reconciliation.sql` — Reconciles reported default classifications with behavioural delinquency.
2. `02_Stale_Status_Loans.sql` — Identifies loans with 90+ DPD that retain non-default status classifications.
3. `03_Outstanding_Balance_EAD.sql` — Analyses outstanding balances and Exposure at Default (EAD).

The repository currently includes these validation scripts. The complete database creation, data-loading, cleaning, and transformation scripts are not included.

## Power BI File Availability

The original Power BI `.pbix` file is approximately 214 MB and is excluded from this GitHub repository because of GitHub's individual file-size limit.

A downloadable copy can be shared through Google Drive or OneDrive.

**Power BI Download:** Add your trusted download link here when available.

## Data & Reproducibility

The project uses five synthetic source datasets covering:

- Companies
- Loans
- Repayments
- Monthly Financials
- Transactions

The raw source datasets and large database file are not included in this repository.

Python analysis scripts and analytical outputs are included. Reproducing the complete workflow requires access to the corresponding source datasets and database environment.

## Limitations & Assumptions

- The dataset is synthetic and does not represent real-world lending statistics.
- LGD of 45% is an analytical assumption and is not calibrated against actual recovery data.
- The portfolio-wide probability-of-default measure represents a cumulative three-year count rate, not a 12-month PD.
- Restructured loans are assessed against their original repayment schedules because revised restructuring terms are not available.
- SQL validation scripts are included, but the complete warehouse deployment scripts are not included.

## Project Documentation

- [Project Description](Documentation/Project_Description.pdf)
- [Technical & Analytical Documentation](Documentation/Project_Documentation.pdf)
- [Star Schema Architecture](Documentation/Star_Schema.png)

---

<p align="center">
  <strong>Egypt SME Data Warehouse — The Hidden Credit Risk</strong>
  <br>
  Credit Risk Analytics · Data Warehousing · Business Intelligence
  <br>
  <sub>Portfolio Cut-off: 30 June 2026 | Data Type: Synthetic</sub>
</p>
