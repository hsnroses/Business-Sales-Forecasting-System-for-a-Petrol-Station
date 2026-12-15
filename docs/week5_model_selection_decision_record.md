# Week 5: Model Selection Decision Record (MSDR)

## 1. Project Overview

The project aims to develop a Business Sales Forecasting System for a Petrol Station. The system analyses historical monthly sales data and predicts future sales revenue for Fuel Sales and Kedai Mesra Sales.

Three forecasting models were evaluated: Naive Forecasting, Linear Regression and Random Forest Regression.

## 2. Build, Buy or Fine-Tune Decision

**Selected Approach: Build**

The Build approach was selected because the project requires forecasting models that can be developed and tested using the available historical sales data. Python and Scikit-learn provide suitable tools for developing these models.

Buying an existing forecasting solution was not selected because it may introduce unnecessary costs and may not provide the flexibility required for this project. Fine-tuning was also not selected because the project uses structured numerical sales data rather than a pre-trained AI model.

## 3. Model Evaluation Results

The models were evaluated using historical monthly sales data from November 2021 until October 2026. The testing period covered January 2026 until October 2026.

| Category | Model | MAE (RM) | RMSE (RM) | MAPE |
|---|---|---:|---:|---:|
| Fuel Sales | Naive | 443,178.38 | 561,838.76 | 18.81% |
| Fuel Sales | Linear Regression | 568,094.04 | 668,763.86 | 20.79% |
| Fuel Sales | Random Forest | 455,448.49 | 528,333.26 | 18.01% |
| Kedai Mesra Sales | Naive | 36,852.50 | 46,827.30 | 14.32% |
| Kedai Mesra Sales | Linear Regression | 22,529.22 | 32,794.26 | 8.17% |
| Kedai Mesra Sales | Random Forest | 26,927.07 | 35,174.76 | 10.25% |

## 4. Selected Forecasting Models

### 4.1 Fuel Sales – Naive Forecasting

The Naive model was selected for Fuel Sales because it achieved the lowest MAE of RM443,178.38. Although Random Forest achieved lower RMSE and MAPE values, the Naive model had the lowest average absolute prediction error.

### 4.2 Kedai Mesra Sales – Linear Regression

Linear Regression was selected for Kedai Mesra Sales because it achieved the lowest MAE, RMSE and MAPE. Its MAE was RM22,529.22, which was approximately 38.9% lower than the Naive baseline.

## 5. Engineering Considerations

- **Data Privacy:** Historical sales data can be processed locally without sending business records to an external forecasting service.
- **Transparency:** The selected models can be developed and evaluated using Python libraries.
- **Performance:** Different models can be selected for each sales category based on their evaluation results.
- **Cost:** The selected models use open-source Python libraries and can run on the available development environment.
- **Control:** The project can control data preprocessing, model training, evaluation and forecast presentation.
- **Maintenance:** The models can be retrained when new monthly sales records become available.

## 6. Limitations and Risks

The evaluation used ten testing months from January 2026 until October 2026. Therefore, the results may not represent all future sales conditions.

Fuel Sales had relatively high prediction errors, which may be related to changes in sales patterns. Further investigation of historical records and business conditions may help improve future forecasts.

The forecasts are estimates based on historical data and should support business planning rather than replace business decisions.

## 7. Final Decision

The project will use the Build approach with different forecasting models for each sales category.

- Fuel Sales: Naive Forecasting.
- Kedai Mesra Sales: Linear Regression.

These models were selected based on their evaluation results, with MAE used as the primary selection metric. The selected models will be used in the sales forecasting system and presented through the dashboard.
