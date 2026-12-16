

## Week 5 — Model Selection

The Week 5 model-selection experiment compares three forecasting candidates using a chronological expanding-window evaluation.

- **Approach:** Build the forecasting workflow using Python and Scikit-learn.
- **Data period:** November 2021–October 2026 (60 monthly observations per category).
- **Test period:** January–October 2026 (10 months).
- **Models:** Naive Forecasting, Linear Regression and Random Forest Regression.
- **Metrics:** MAE, RMSE, MAPE and average execution time.
- **Primary selection metric:** MAE.

### Week 5 results

| Category | Model | MAE (RM) | RMSE (RM) | MAPE | Decision |
|---|---|---:|---:|---:|---|
| Fuel Sales | Naive | 443,178.38 | 561,838.76 | 18.81% | Selected |
| Fuel Sales | Linear Regression | 568,094.04 | 668,763.86 | 20.79% | Not selected |
| Fuel Sales | Random Forest | 455,448.49 | 528,333.26 | 18.01% | Not selected |
| Kedai Mesra Sales | Naive | 36,852.50 | 46,827.30 | 14.32% | Not selected |
| Kedai Mesra Sales | Linear Regression | 22,529.22 | 32,794.26 | 8.17% | Selected |
| Kedai Mesra Sales | Random Forest | 26,927.07 | 35,174.76 | 10.25% | Not selected |

**Selected models:** Naive Forecasting for Fuel Sales and Linear Regression for Kedai Mesra Sales. Fuel Naive has the lowest MAE, while Random Forest has better Fuel RMSE and MAPE. Linear Regression is best across all three error metrics for Kedai Mesra Sales.

### Week 5 artefacts

| File | Description |
|---|---|
| [docs/week5_model_selection_decision_record.md](docs/week5_model_selection_decision_record.md) | Full 10-section Model Selection Decision Record |
| [evaluation/week5_evaluation_results.csv](evaluation/week5_evaluation_results.csv) | Aggregate evaluation metrics for all six category/model combinations |
| [evaluation/week5_private_eval.json](evaluation/week5_private_eval.json) | Machine-readable evaluation configuration, aggregate results and decisions |
| [notebooks/week5_model_selection.ipynb](notebooks/week5_model_selection.ipynb) | Notebook to prepare monthly targets, run expanding-window evaluation, calculate metrics and plot selected models |

The ten-month test period is limited, especially for Fuel Sales where absolute forecast errors remain high. Results are an initial prototype comparison and do not guarantee future sales. Forecasts are estimates and are not automated purchasing instructions.

