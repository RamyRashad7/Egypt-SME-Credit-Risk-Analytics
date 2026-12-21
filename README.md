# Egypt SME Data Warehouse — The Hidden Credit Risk

An end-to-end data analytics project that transforms synthetic Egyptian SME lending data into a SQL Server data warehouse and two business-intelligence solutions: Power BI and Tableau.

> **Data notice:** The portfolio data used in this project is synthetic. The findings demonstrate an analytical approach and must not be interpreted as actual Egyptian lending-market statistics.

## Project Overview

The project examines the credit portfolio of 2,000 Egyptian SMEs from July 2023 to June 2026. Five source datasets are cleaned, standardised and modelled into a star schema, then used for credit-risk analysis and reporting.

The central question is whether loan status accurately reflects repayment behaviour. The analysis compares the reported status-based default measure with a behavioural definition based on installments more than 90 days past due (90+ DPD) as of 30 June 2026.

## Key Findings

| Metric | Result |
|---|---:|
| Companies | 2,000 |
| Loans | 1,601 |
| Total disbursed | EGP 919.6M |
| Outstanding balance (EAD) | EGP 193.9M |
| Reported status-based default rate (by disbursed value) | 3.72% |
| 90+ DPD default rate (by disbursed value) | 6.18% |
| Loans at 90+ DPD | 146 |
| Loans at 90+ DPD but labelled Active / Rescheduled / Restructured | 42 |

**Main insight:** The status-based measure reports a 3.72% default rate by disbursed value, while the 90+ DPD measure reports 6.18%. This is a 2.46 percentage-point gap. The 42 loans behind the discrepancy represent a group requiring review.

## Business Problem

Credit teams may rely on a loan-status field that is not updated in line with actual repayment behaviour. When this happens, portfolio reports can understate delinquency and credit risk.

The source data also contains quality issues such as duplicate records, inconsistent date and period formats, text-formatted amounts, inconsistent interest-rate scales and category-label variations.

## Solution & Workflow

1. **Source data:** Five synthetic CSV datasets covering companies, loans, repayments, monthly financials and transactions.
2. **Data preparation:** Deduplication, type conversion, date parsing, category standardisation and visible flags for estimated or repaired values.
3. **Data warehouse:** A SQL Server star schema with fact and dimension tables, plus a reporting layer.
4. **Business intelligence:** Power BI report and Tableau dashboards for portfolio structure, repayment behaviour and credit-risk analysis.
5. **Independent validation:** Python analysis recalculates headline metrics from the source CSV data and compares reported status with repayment behaviour.

## Data Warehouse Model

The documented warehouse includes these fact tables:

- `FactLoans`
- `FactRepayments`
- `FactMonthlyFinancials`
- `FactTransactions`

Key dimensions include:

- `DimCompany`
- `DimDate`
- `DimLoan`
- `DimTransactionType`

The model uses shared dimensions to support analysis across the different business processes. `FactRepayments` uses separate date roles for due date and paid date.

## Dashboards & Screenshots

Dashboard screenshots are available in [`Screenshots/`](Screenshots/).

### Power BI
The documented Power BI report contains six pages:

- Home
- Executive
- Risk
- Credit Decision
- Early Warning
- Customer Behaviour

### Tableau
The Tableau workbook contains four dashboards:

- Portfolio Structure & Cohorts
- Customer 360 — Value & Behavior
- Credit Variables, Seasonality & Geo
- Early Warning & Transaction Behavior

The packaged Tableau workbook is available at [`Tableau/SME_Credit_Portfolio.twbx`](Tableau/SME_Credit_Portfolio.twbx).

## Tools & Technologies

- **SQL Server / T-SQL** — data warehouse and SQL validation
- **Power BI / DAX** — interactive reporting and measures
- **Tableau** — interactive dashboards
- **Python** — independent analysis and validation
- **Python libraries:** pandas, NumPy, SciPy and Matplotlib

## Repository Structure

```text
Egypt-SME-Credit-Risk/
│
├── README.md
├── .gitignore
│
├── Documentation/
│   ├── Project_Description.pdf
│   └── Project_Documentation.pdf
│
├── Screenshots/
│   ├── PowerBI/
│   └── Tableau/
│
├── PowerBI/
│   └── README.md
│       # The PBIX file is stored externally because it exceeds GitHub's
│       # 100 MB per-file limit. Add a trusted download link here.
│
├── Tableau/
│   └── SME_Credit_Portfolio.twbx
│
├── SQL/
│   ├── Database_Creation/
│   ├── Data_Cleaning/
│   ├── Transformations/
│   └── Data_Validation/
│
└── Analysis/
    ├── analysis.py
    ├── charts.py
    └── output/
```

Only keep folders that contain actual project files. Empty folders are not tracked by Git; add a small README or `.gitkeep` only when you need to preserve an intentionally empty folder.

## SQL Implementation Status

The project documentation describes the SQL Server warehouse and three validation queries (default reconciliation, the 42 stale-status loans and outstanding balance). However, the original database-creation, cleaning and transformation scripts were not included in the materials reviewed, and the validation queries were not executed in SQL Server.

Add the actual `.sql` files to the corresponding `SQL/` subfolders before describing those scripts as delivered or reproducible. Do not recreate or claim scripts that are not part of the project.

## Power BI File

The original `.pbix` file is approximately 214 MB, so it is intentionally excluded from this Git repository. Add a Google Drive, OneDrive or other trusted download link in `PowerBI/README.md` if you want reviewers to access it.

Before sharing, consider optimising a copy of the PBIX in Power BI Desktop. The project review identified repeated loading of the large transaction ledger and unused raw/reporting/backup tables as major contributors to file size. Verify dependencies before removing or changing any model tables.

## Data & Reproducibility

The source datasets are synthetic. If you are permitted to redistribute them, place appropriately sized, non-sensitive source files in `Data/`. Otherwise, keep the raw data out of GitHub and document how a reviewer can obtain or regenerate it.

The project documentation describes Python validation using the original CSV files. Include the actual analysis scripts and a dependency file (for example, `requirements.txt`) if you want others to reproduce that workflow.

## Limitations

- The dataset is synthetic; results are illustrative, not real-world portfolio estimates.
- LGD of 45% is a model assumption and is not calibrated.
- The portfolio-wide probability-of-default measure is a cumulative three-year count rate, not a 12-month PD.
- Restructured loans are assessed against their original schedules because revised restructuring terms are not present in the data.
- SQL validation queries are documented as written but were not executed in SQL Server in the reviewed documentation.

## Documentation

- [Project Description](Documentation/Project_Description.pdf)
- [Technical & Analytical Documentation](Documentation/Project_Documentation.pdf)

---

**Project:** Egypt SME Data Warehouse — The Hidden Credit Risk  
**Portfolio cut-off:** 30 June 2026  
**Data type:** Synthetic
