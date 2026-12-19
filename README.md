# Management KPI Dashboard

## Project Overview

This project focuses on building a Management KPI Dashboard using Power BI.

The dashboard helps monitor sales performance, profitability, returns, and regional performance using interactive visualizations.

## Input Files

The project uses the following input files:

- `retail-sales-raw.csv`
- `data-dictionary.csv`
- `validation-template.csv`
- `dashboard-validation.xlsx`
- `cleaned_transactions.csv`

The cleaned transaction data is used to build the Power BI dashboard.

## Dashboard KPIs

The dashboard includes four key performance indicators:

- Net Sales
- Gross Profit
- Gross Margin Percentage
- Return Rate

It also includes:
- Monthly sales trend
- Category-wise gross profit comparison
- Region-wise net sales comparison
- Month and region filters

## KPI Definitions

- **Net Sales:** Total sales amount from valid, non-returned transactions.
- **Gross Profit:** Net sales minus the cost of goods sold.
- **Gross Margin Percentage:** Gross profit divided by net sales, multiplied by 100.
- **Return Rate:** Number of returned valid transactions divided by total valid transactions, multiplied by 100.

## Validation Status

The following validation cases were tested:

- T01: Normal input – Pass
- T02: Missing or empty input – Pass
- T03: Constraint violation – Pass
- T04: Filter validation – Pass

All four validation tests passed. The validation script correctly identified empty input and invalid quantity values.

## Reconciliation with Task 2

The Power BI dashboard KPI results were compared with the Task 2 Python analysis results.

| KPI | Task 2 – Python | Task 3 – Power BI | Status |
|---|---:|---:|---|
| Net Sales | 699,180 | 699,180 | Pass |
| Gross Profit | 244,662.88 | 244.66K | Pass |
| Gross Margin | 34.99% | 34.99% | Pass |
| Return Rate | 8.07% | 8.07% | Pass |

All four KPI results matched the Task 2 results.

Month and Region slicers were also tested successfully.

## How to Open the Dashboard

1. Open Power BI Desktop.
2. Open `Build_Management_KPI_Dashboard_Final_v2.pbix`.
3. Use the Month and Region slicers to filter the dashboard.
4. Review the KPI cards and charts.

## Assumptions and Limitations

- The dashboard uses the cleaned transaction data.
- KPI results depend on the quality and completeness of the input data.
- Empty input and invalid quantity tests are checked using the Python validation script.
- Dashboard KPI totals were reconciled with Task 2 Python results.
- Net Sales, Gross Profit, Gross Margin, and Return Rate matched the Task 2 results.
- Month and Region slicers were tested successfully.