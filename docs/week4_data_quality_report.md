# Week 4: Data Quality Assessment and Validation

## 1. Purpose

This report records the data quality checks carried out on the prepared petrol station sales datasets before forecasting model development. Fuel and Kedai Mesra data are assessed separately because they come from different worksheets and have different data structures.

The assessment focuses on missing values, monthly coverage, data consistency, invalid sales values, and whether the prepared data is suitable for the next project stage.

## 2. Datasets Assessed

The Week 3 pipeline generated four CSV files:

| Dataset | Records | Columns | Main purpose |
|---|---:|---:|---|
| `prepared_fuel_sales.csv` | 69 | 7 | Prepared fuel product sales records |
| `prepared_kedai_mesra_sales.csv` | 24 | 11 | Prepared Kedai Mesra summary records |
| `monthly_fuel_sales.csv` | 23 | 2 | Monthly fuel sales revenue |
| `monthly_kedai_mesra_sales.csv` | 24 | 2 | Monthly Kedai Mesra sales revenue |

The source data covers November 2024 to October 2026. The monthly datasets are used for the planned forecasting task.

## 3. Data Quality Findings

### 3.1 Fuel Sales

| Check | Finding | Impact |
|---|---|---|
| Missing sales amounts | Three missing `Amount_RM` values in the prepared fuel records, all for April 2026 (Diesel Euro, Primax 95 and Primax 97). | The affected product revenue values need to be checked before finalising fuel totals. |
| Monthly data coverage | The monthly fuel dataset contains 23 records. The Week 3 inventory/manifest records that May 2025 fuel data is unavailable in the source. | The missing period must be considered during time-series preparation and evaluation. |
| Missing monthly value | One missing `Fuel_Sales_RM` value is recorded in the monthly fuel dataset. | Do not treat the missing value as zero without evidence. |
| Source reconciliation | The Week 3 inventory recorded a RM0.20 difference between pump and product totals for June 2025. | Keep this difference documented and investigate if it affects the selected target data. |

**Fuel assessment:** Fuel data is not fully ready for final forecasting. The April 2026 missing amounts and the missing May 2025 source period must be investigated. Missing values should remain missing until verified against the original records or the data owner.

### 3.2 Kedai Mesra Sales

| Check | Finding | Impact |
|---|---|---|
| Monthly sales completeness | The monthly Kedai Mesra dataset contains 24 records with no missing monthly sales values. | Suitable for initial monthly sales analysis and prototype forecasting. |
| Date consistency | The records are sorted by month, with no duplicate months or missing months in the 24-month period. | Monthly sequence is consistent for the current dataset. |
| Sales values | No negative monthly sales values were found in the completed quality check. | No negative-value issue was identified in the target monthly sales column. |
| May 2025 value | RM98,527.72 was checked against the original workbook and confirmed by the user. | Retain the source value; do not replace it simply because it is lower than surrounding months. |
| Supporting breakdown fields | Some royalty/category breakdown fields are missing in the source, including April 2026 details. The monthly total sales target remains available. | Use the complete monthly total sales field for the current forecasting target; do not assume missing breakdown values are zero. |

**Kedai Mesra assessment:** The monthly total sales dataset passed the completed checks for missing target values, date sequence, duplicate months, and negative sales values. The unusual May 2025 value was verified against the original workbook and retained.

## 4. Data Handling Decisions

The following rules are applied to avoid introducing unsupported values:

1. Missing sales values are not automatically replaced with zero because missing data does not necessarily mean there were no sales.
2. Fuel and Kedai Mesra datasets remain separate because their source structures and sales fields differ.
3. The forecasting target is monthly sales revenue, not royalty amount or profit.
4. The May 2025 Kedai Mesra value of RM98,527.72 is retained because it was checked against the original workbook.
5. Missing supporting breakdown fields do not invalidate a complete monthly total sales value, but they limit category-level analysis for the affected periods.
6. Any unresolved source issue must be recorded before the affected data is used for final model evaluation.

## 5. Data Quality Gate

**Decision: GO WITH CONDITIONS**

- **Kedai Mesra monthly total sales:** GO for initial historical analysis and coursework prototype forecasting. The 24-month target series passed the documented completeness and monthly-sequence checks. The limited history should still be stated as a modelling limitation.
- **Fuel monthly sales:** CONDITIONAL. Do not treat the fuel dataset as fully ready for final forecasting until the missing April 2026 product amounts and the missing May 2025 source period have been investigated.
- **Overall project:** Continue with data exploration and model preparation using the suitable dataset, while keeping unresolved fuel issues visible. This decision does not mean that all source data is complete or that a forecasting model has already passed evaluation.

## 6. Unresolved Actions

- [ ] Ask the data owner to confirm the missing May 2025 fuel records and the three April 2026 fuel product amounts.
- [ ] Reconcile fuel product and pump totals where differences are recorded.
- [ ] Re-run the data quality checks after any corrected source data is received.
- [ ] Confirm permission to use and share the business data before publishing any confidential records.
- [ ] Keep the source workbook, prepared CSV files, and pipeline manifest aligned when the data is updated.
- [ ] Record the final forecasting period and chronological train/test split before model evaluation.

## 7. Conclusion

The Week 4 assessment identified different levels of readiness between the two sales categories. Kedai Mesra monthly total sales can be used for initial forecasting work, while fuel data requires further source verification. These findings will guide the next stage of exploratory data analysis and forecasting preparation.
