
# FYNOVA Sales Analytics — Milestone 1

## 1. Overview

FYNOVA is a financial intelligence and business analytics platform.

This module calculates preliminary sales metrics from retail transaction data.

## 2. Business Objective

Provide an initial view of business sales performance by measuring:
- Gross sales revenue
- Returns value
- Net sales revenue
- Total transaction records

## 3. Technology Stack

- Python 3.11
- Pandas
- Excel and CSV data processing
- Git and GitHub

## 4. Architecture

DataLoader
    ↓
Processed Retail Dataset
    ↓
Sales Analytics Module
    ↓
Sales Metrics
    ↓
Reporting / Future API / Dashboard

## 5. Calculation Logic

Transaction Revenue = Quantity × Price

Gross Sales = Sum of positive transaction revenue

Returns Value = Absolute sum of negative transaction revenue

Net Sales = Gross Sales − Returns Value

## 6. Implementation Decisions

- Dataset loading is handled separately by DataLoader.
- Sales calculations are handled by the analytics module.
- Required columns are validated before calculations.
- Pandas vectorized operations are used instead of explicit row-by-row Python loops.
- Results are returned as a dictionary instead of being printed inside the analytics function.
- Raw data is preserved without modification.

## 7. Dataset

Source: UCI Online Retail II

Format: CSV

Records: 525,461

Columns include:
- Invoice
- StockCode
- Description
- Quantity
- InvoiceDate
- Price
- Customer ID
- Country

## 8. Initial Results

| Metric | Value |
|---|---:|
| Total Records | 525,461 |
| Gross Sales | 10,306,265.59 |
| Returns Value | 766,780.96 |
| Net Sales | 9,539,484.63 |

Currency is assumed to be GBP based on the dataset context.
Currency handling and business rules require further verification.

## 9. Testing

### Sample Dataset

Quantity: [5, 2, -3]

Price: [10, 20, 10]

Expected Revenue: [50, 40, -30]

Expected Gross Sales: 90

Expected Returns Value: 30

Expected Net Sales: 60

Sample execution passed.

### Real Dataset

The analytics module successfully processed 525,461 records.

## 10. Current Limitations

- Cancelled invoices are not yet handled through finalized business rules.
- Duplicate transactions have not been resolved.
- Missing customer IDs are not yet handled in customer analytics.
- Non-positive prices and unusual quantities require further investigation.
- Metrics are preliminary and not yet audited financial figures.

## 11. Next Milestones

- Finalize data quality and transaction handling rules.
- Expand sales analytics.
- Develop customer and product analytics.
- Build geographic and time-series analytics.
- Develop forecasting, anomaly detection, and financial risk modules.
- Build API and dashboard integrations.

## 12. Interview Preparation

Why use vectorized operations?

Pandas vectorized operations perform calculations across entire columns without explicit Python-level loops, improving code clarity and generally reducing execution time for large datasets.

Why separate data loading and analytics?

Separation of responsibilities improves maintainability, reusability, and testability. The analytics module can later be reused by APIs, dashboards, and automated tests.
