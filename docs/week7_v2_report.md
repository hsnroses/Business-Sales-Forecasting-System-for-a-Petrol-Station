# Week 7 – Explainable Forecast Output Enhancement

## 1. Introduction

Week 7 improves the existing Petrol Station Sales Forecasting System by adding explainable information to its forecast outputs. The original V1 forecasting models are retained.

## 2. Enhancement Design

The selected models remain unchanged:
- Fuel Sales: Naive
- Kedai Mesra Sales: Linear Regression

V2 adds:
- Previous month's actual sales (RM)
- Difference between forecast and previous actual sales (RM)
- Percentage change (%)
- Sales trend (Increase, Decrease, or No Change)
- A short text explanation

When previous actual sales are zero, percentage change is returned as null to avoid division by zero.

## 3. Implementation

The new module `src/ai_service_v2.py` calls the original V1 forecasting service and adds explanation fields to its result. It reuses the V1 input validation and chronological sorting process.

The original V1 service and configuration are not modified. V2 is configured separately through `config/week7_v2_bundle.json`.

## 4. Testing and Evaluation

### 4.1 Enhancement Checks

All 10 enhancement checks passed. These checks covered forecast preservation, previous actual retrieval, difference calculation, percentage calculation, and safe handling when previous actual sales are zero.

### 4.2 Integration and Validation Tests

All 9 integration and validation tests passed. Tests covered valid input, preservation of the original Naive forecast, correct previous actual retrieval, unsorted records, empty input, missing columns, negative sales, duplicate months, and invalid categories.

### 4.3 V1 and V2 Comparison

Both versions were evaluated using the original expanding-window, one-month-ahead evaluation method. The evaluation period was January 2026 to October 2026, with 10 test months per category.

A total of 20 matched forecasts were compared across the two selected categories.

| Category | Model | Version | MAE (RM) | RMSE (RM) | MAPE (%) |
|---|---|---|---:|---:|---:|
| Fuel Sales | Naive | V1 and V2 | 443,178.38 | 561,838.76 | 18.81 |
| Kedai Mesra Sales | Linear Regression | V1 and V2 | 22,529.22 | 32,794.26 | 8.17 |

All matched V1 and V2 forecast values were identical. The enhancement therefore did not change forecast accuracy.

The measured average execution times were:
- Fuel Sales: V1 0.001543 seconds; V2 0.002763 seconds.
- Kedai Mesra Sales: V1 0.002107 seconds; V2 0.003299 seconds.

V2 required slightly more execution time because it performs additional explanation calculations.

## 5. Conclusion

Week 7 successfully added previous-month comparison information and a simple trend explanation to the forecasting output. The original forecasting models, predictions, and validation process were preserved. All 10 enhancement checks and 9 integration tests passed, and all 20 matched forecasts were identical between V1 and V2.

The forecasts remain estimates and should not be treated as guaranteed future sales or automatic purchasing instructions.
