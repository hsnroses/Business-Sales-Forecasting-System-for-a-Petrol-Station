# Week 6: AI Integration Report

## 1. Introduction

This week focused on integrating the selected forecasting models into a reusable AI forecasting service for the Business Sales Forecasting System for a Petrol Station.

The system uses historical monthly sales data to generate one-month-ahead forecasts for two business categories: Fuel Sales and Kedai Mesra Sales.

## 2. System Integration

The forecasting service was developed using Python and Pandas.

Two forecasting models selected during Week 5 were integrated:

| Business Category | Selected Model | Forecasting Method |
|---|---|---|
| Fuel Sales | Naive | Uses the previous month's actual sales. |
| Kedai Mesra Sales | Linear Regression | Uses Month_Number and Month_Of_Year features. |

The system uses a JSON configuration file to manage the selected models, forecast settings, validation rules and output settings.

The forecasting service was implemented in `src/ai_service.py`.

## 3. Dataset Integration

The system uses the cleaned petrol station dataset containing 60 months of historical records, from November 2021 to October 2026.

The dataset contains two main categories:

- Fuel Sales: Fuel sales records from the Fuel_Product worksheet.
- Kedai Mesra Sales: Monthly sales records from the Kedai_Mesra_Sales worksheet.

Fuel sales were aggregated by month using Amount_RM. Kedai Mesra sales used Total_Sales_RM as the forecasting target.

## 4. Input and Output Validation

Input validation was implemented to reject invalid data before forecasting.

The validation checks include:

- Missing values.
- Negative sales values.
- Duplicate months.
- Missing months.
- Invalid dates.
- Non-numeric and infinite sales values.

Output validation ensures that generated predictions are finite and non-negative.

## 5. Testing Results

The following tests were conducted:

| Test Category | Passed | Failed |
|---|---:|---:|
| Input Validation | 6 | 0 |
| Output Validation | 3 | 0 |
| Security Tests | 6 | 0 |
| Integration Tests | 2 | 0 |
| **Total** | **17** | **0** |

All 17 tests passed successfully.

The integration tests also confirmed that both forecasting models could process the actual dataset and generate the expected forecast outputs.

## 6. Forecasting Results

The integrated system generated the following forecasts for November 2026:

| Category | Model | Predicted Sales (RM) | Status |
|---|---|---:|---|
| Fuel Sales | Naive | 3,193,763.81 | PASS |
| Kedai Mesra Sales | Linear Regression | 255,452.00 | PASS |

Both categories successfully processed 60 historical monthly records.

These results confirm that the selected models were successfully integrated into the forecasting service.

## 7. Limitations

The current system uses historical sales data only. External factors such as fuel price changes, promotions, public holidays and economic conditions are not included.

The system generates monthly forecasts but does not automatically make business decisions, purchase stock or update its models.

The November 2026 predictions are estimates and have not yet been verified against actual November sales.

## 8. Conclusion

The Week 6 AI integration was completed successfully. The selected forecasting models were integrated into a reusable Python service with configuration management, input validation and output validation.

All 17 validation, security and integration tests passed.

The system successfully generated one-month-ahead forecasts for Fuel Sales and Kedai Mesra Sales using the actual petrol station dataset.

This integration provides a foundation for the next development stage, where the forecasting system can be further improved and evaluated.