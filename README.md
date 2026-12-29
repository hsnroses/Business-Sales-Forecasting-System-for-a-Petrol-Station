# Business Sales Forecasting System for a Petrol Station

> This project aims to analyse historical petrol station sales data, identify monthly sales patterns, and develop machine learning models to forecast future sales for fuel products and Kedai Mesra categories.

## Problem Statement

Petrol stations generate sales data from different sources, including fuel sales and convenience store products. However, analysing historical sales records and predicting future sales can be challenging when information is stored across different records and categories.

Without proper analysis, business operators may find it difficult to identify sales trends, compare monthly performance, and estimate future sales. This project explores the use of data processing and machine learning techniques to analyse historical sales data and forecast future monthly sales.

## Evidence of the Problem

- The [UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail) provides transaction records that can be analysed to identify sales patterns and customer purchasing behaviour.
- The [Sample Superstore Dataset](https://www.kaggle.com/datasets?search=sample+superstore) provides business sales information for analysing sales performance and trends.
- Time-series forecasting methods use historical observations to estimate future values and support business planning ([Scikit-learn Documentation](https://scikit-learn.org/stable/)).

## Initial Related Work / Existing Approaches

- **Microsoft Power BI:** Provides business intelligence features for analysing historical data and presenting sales trends through dashboards.
- **Tableau:** Supports business data exploration and visualisation to identify patterns and trends.
- **Machine learning-based sales forecasting:** Uses historical sales observations to predict future sales and estimate business demand.

## Engineering Gap / Limitation

Existing business intelligence tools provide useful features for analysing historical sales data, but analysing past performance and forecasting future sales are different tasks. Businesses may require additional data preparation and forecasting models to estimate future sales based on their historical records.

This project focuses on developing a sales forecasting system that processes historical petrol station sales data, identifies monthly sales patterns, and predicts future sales for fuel types and Kedai Mesra categories. This is a practical engineering application, not a claim of scientific novelty.

## Project Objectives

- **O1:** To analyse historical petrol station sales data and identify monthly sales trends and patterns.
- **O2:** To develop machine learning-based forecasting models for predicting future monthly sales.
- **O3:** To evaluate forecasting model performance using appropriate evaluation metrics.

## Target Users

Petrol station operators and management, with a focus on understanding historical sales performance and estimating future sales.

## Application Scope

**Supported tasks:** process Excel and CSV sales records, inspect and prepare historical sales data, analyse fuel sales by fuel type, analyse Kedai Mesra sales by available product categories, aggregate sales records into monthly data, forecast future monthly sales, evaluate forecasting performance, and present historical trends and forecast results.

**Out of scope:** automated purchasing and stock replenishment, individual product-level inventory optimisation without SKU-level data, profit prediction without cost and margin information, automated business decision-making, and general-purpose AI chatbot functionality.

## Main Features

- Excel and CSV sales data processing
- Historical sales data inspection and cleaning
- Fuel sales analysis by fuel type
- Kedai Mesra sales analysis by product category
- Monthly sales aggregation
- Machine learning-based sales forecasting
- Forecasting performance evaluation
- Sales trend and forecast visualisation

## Data Sources

The primary data source is a petrol station sales dataset, subject to appropriate access permission.

The cleaned owner-provided workbook used by the current forecasting implementation contains two sheets:

- `Fuel_Product` — Monthly fuel product sales records, including transactions, volume, and sales amount.
- `Kedai_Mesra_Sales` — Monthly Kedai Mesra sales totals and related sales fields.

The forecasting workflow uses 60 monthly observations from November 2021 to October 2026. Fuel sales are aggregated by month from `Amount_RM`; Kedai Mesra forecasting uses `Total_Sales_RM`.

The owner-provided workbook is kept locally and excluded from the public Git repository. Only appropriate processed outputs, code, configuration, evaluation results, and documentation are tracked.

## Requirements Summary

Full details are documented in [\`docs/week2_requirements.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_requirements.md).

| **Type** | **IDs** | **Focus** |
|---|---|---|
| Functional | FR1–FR3 | Historical sales analysis, monthly sales forecasting, and forecasting result presentation |
| Non-functional | NFR1–NFR3 | Forecast accuracy, data quality, and system usability |
| Responsible AI | RAI1–RAI3 | Data privacy, data provenance, and communicating forecasting limitations |

*Note: Requirement IDs and descriptions should match the final versions in `week2_requirements.md`.*

## Evaluation Plan

The forecasting models will be evaluated using historical sales data and a suitable time-based validation approach. Full criteria will be documented in [\`docs/week2_evaluation_criteria.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_evaluation_criteria.md).

| **Criterion** | **Metric** | **Purpose** |
|---|---|---|
| Forecasting error | MAE | Measures average absolute prediction error |
| Large prediction errors | RMSE | Gives greater weight to larger prediction errors |
| Percentage error | MAPE | Measures prediction error relative to actual sales |

**Evaluation approach:** Compare suitable forecasting models using the same test period and historical sales data. The final model will be selected based on forecasting performance and dataset characteristics.

## V1 Architecture

<img width="3600" height="3045" alt="week3_pipeline_diagram png" src="https://github.com/user-attachments/assets/f62ec87e-05fe-491f-923e-27929d9836c4" />

The V1 architecture will show the main data processing and forecasting workflow:

**Sales Data → Data Ingestion → Data Inspection → Data Preparation → Data Validation → Prepared Monthly Sales Data → Forecasting Model → Forecast Results**

The system will process fuel and Kedai Mesra sales data separately where their structures and meanings differ. Architecture decisions, trade-offs, and requirements traceability will be documented in [\`docs/week2_architecture_decisions.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_architecture_decisions.md).

## Technology Stack (Provisional)

Specific technologies will be selected and refined during implementation. Current candidates:

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Google Colab
- Excel / CSV
- Streamlit (for dashboard development, if included)

## Responsible AI

- Protect confidential business information and use data only with appropriate permission.
- Record data sources, versions, and preparation steps to maintain data provenance.
- Check missing, inconsistent, and invalid records before model development.
- Present forecasts as estimates rather than guaranteed future sales.
- Explain model limitations and avoid making unsupported business claims.
- Use appropriate evaluation methods to assess forecasting performance.

## Documentation

| **File** | **Description** |
|---|---|
| [\`docs/week1_project_scope.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week1_project_scope.md) | Week 1 project scope and problem definition |
| [docs/week2_requirements.md](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_requirements.md) | Project framing, application scope, functional, non-functional, and Responsible AI requirements |
| [docs/week2_evaluation_criteria.md](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_evaluation_criteria.md) | Forecasting evaluation criteria and metrics |
| [docs/week2_architecture_decisions.md](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_architecture_decisions.md) | Architecture decisions, trade-offs, and requirements traceability |
| [\`docs/week2_system_architecture_v1.png\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week2_system_architecture_v1.png) | Initial V1 conceptual architecture diagram |
| [\`docs/week3_data_inventory.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week3_data_inventory.md) | Data sources, structure, access, and inspection evidence |
| [\`docs/week3_pipeline_diagram.png.png\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week3_pipeline_diagram.png.png) | Week 3 data pipeline architecture |
| [\`docs/week3_pipeline_decisions.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week3_pipeline_decisions.md) | Data pipeline decisions and justifications |
| [\`notebooks/week3_pipeline.ipynb\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/notebooks/week3_pipeline.ipynb) | Executable data ingestion and preparation pipeline |
| [\`docs/week4_data_quality_report.md\`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week4_data_quality_report.md) | Week 4 data quality findings, dataset readiness decision, and unresolved actions |

## Data Quality Gate (Week 4)

Full report: [`docs/week4_data_quality_report.md`](https://github.com/hsnroses/Business-Sales-Forecasting-System-for-a-Petrol-Station/blob/main/docs/week4_data_quality_report.md).

- **Decision:** GO WITH CONDITIONS. Kedai Mesra monthly total sales is suitable for initial historical analysis and prototype forecasting. Fuel sales remain conditional until the missing source data is investigated.
- **Historical follow-up:** The initial Week 4 checks identified fuel-data issues in the earlier workbook. The later owner-provided cleaned workbook was inspected and used for the Week 5 and Week 6 workflow, with 60 consecutive monthly observations from November 2021 to October 2026 for both forecasting categories.
- **Data protection:** The owner-provided workbook remains local and is excluded from the public repository.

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

## Week 6 — AI Integration and Testing

Week 6 integrated the selected Week 5 models into a reusable Python forecasting service.

- **Service:** `src/ai_service.py` provides the `forecast_sales` function for both sales categories.
- **Selected models:** Naive Forecasting for Fuel Sales and Linear Regression for Kedai Mesra Sales.
- **Configuration:** JSON files define the selected models, forecast horizon, validation settings, dataset sheet names, and service entry point.
- **Forecast horizon:** One month ahead, using 60 historical monthly records per category.
- **Input validation:** Checks required columns, missing or invalid values, non-finite and negative sales, duplicate months, month-start dates, and consecutive monthly periods.
- **Output validation:** Rejects non-finite or negative predictions.
- **Implementation note:** The service implements the same Linear Regression features selected in Week 5 using NumPy least squares. This avoids a Windows compiled-extension loading issue while retaining the model's linear least-squares calculation.

### Week 6 integration results

The integrated service successfully generated the following November 2026 forecasts:

| Category | Selected Model | Forecast (RM) | Historical Records | Status |
|---|---|---:|---:|---|
| Fuel Sales | Naive | 3,193,763.81 | 60 | PASS |
| Kedai Mesra Sales | Linear Regression | 255,452.00 | 60 | PASS |

These are forecasts, not observed November 2026 sales. They have not yet been compared with November actuals.

### Week 6 test results

| Test Category | Passed | Failed |
|---|---:|---:|
| Input validation | 6 | 0 |
| Output validation | 3 | 0 |
| Security tests | 6 | 0 |
| Integration tests | 2 | 0 |
| **Total** | **17** | **0** |

All 17 recorded tests passed.

### Week 6 artefacts

| File | Description |
|---|---|
| `src/ai_service.py` | Reusable forecasting service with input and output validation |
| `config/integration_configs_v1.json` | Forecast settings, selected models, and validation configuration |
| `config/integration_bundle_v1.json` | Integration bundle metadata, data sources, and service entry point |
| `evaluation/week6_validation_tests.py` | Input validation test runner |
| `evaluation/week6_validation_results.csv` | Input validation test results |
| `evaluation/week6_output_validation_tests.py` | Output validation test runner |
| `evaluation/week6_output_validation_results.csv` | Output validation test results |
| `evaluation/week6_security_test_runner.py` | Security-focused input test runner |
| `evaluation/week6_security_tests.csv` | Security test results |
| `evaluation/week6_integration_test.py` | Integration test using the cleaned owner-provided workbook |
| `evaluation/week6_integration_results.csv` | Integration test forecast results |
| `notebooks/week6_ai_integration.ipynb` | Notebook demonstrating configuration loading, dataset integration, forecasting, output checks, and result export |
| `docs/week6_integration_report.md` | Week 6 implementation and testing report |

The service performs deterministic forecasts from the supplied historical data. It does not currently provide continuous model monitoring, automatic retraining, automatic deployment, or automated business decisions.

## Weekly Progress

| **Week** | **Focus** | **Deliverable** | **Status** |
|---|---|---|---|
| W1 | Project scoping and GitHub setup | README and project scope | Complete |
| W2 | Requirements, evaluation planning, and V1 architecture | Requirements, evaluation criteria, V1 architecture, ADR, and traceability matrix | Complete |
| W3 | Data source selection, inspection, preparation, and pipeline implementation | Data inventory, prepared datasets, executable pipeline, manifest, and pipeline documentation | Complete |
| W4 | Data quality assessment and validation | Data quality report with GO WITH CONDITIONS decision and unresolved fuel-data actions | Complete |
| W5 | Model selection and forecasting evaluation | Model Selection Decision Record, evaluation results, and model-selection notebook; Naive selected for Fuel Sales and Linear Regression for Kedai Mesra Sales | Complete |
| W6 | AI integration, validation, security testing, and integration testing | Reusable forecasting service, JSON configuration, integration notebook, integration report, and 17 passing tests | Complete |
| W7 | Explainable forecast output enhancement and V1–V2 evaluation | V2 service and configuration, forecast explanations, 10/10 enhancement checks, 9/9 integration tests, 20 matched V1–V2 forecasts with identical prediction values, evaluation scripts and CSV results, and Week 7 report | Complete |


## Week 7 — Explainable Forecast Output Enhancement

Week 7 adds an explainability layer to the V1 forecasting service. The selected models and original forecast values remain unchanged.

- **V2 service:** `src/ai_service_v2.py` calls the V1 service and adds previous-month actual sales, forecast difference, percentage change, trend, and a short explanation.
- **V2 bundle:** `config/week7_v2_bundle.json` defines the V2 service entry point while reusing the V1 model configuration.
- **Zero-value handling:** Percentage change is returned as null when previous actual sales are zero, avoiding division by zero.
- **Selected models:** Naive Forecasting for Fuel Sales and Linear Regression for Kedai Mesra Sales.

### Week 7 test and evaluation results

| Test / Evaluation | Result |
|---|---:|
| Enhancement checks | 10/10 passed |
| Integration and validation tests | 9/9 passed |
| Matched V1–V2 forecasts | 20 |
| Forecast values preserved | Yes, all identical |

The matched V1 and V2 evaluation used the original expanding-window, one-month-ahead test period from January to October 2026.

| Category | Model | MAE (RM) | RMSE (RM) | MAPE |
|---|---|---:|---:|---:|
| Fuel Sales | Naive | 443,178.38 | 561,838.76 | 18.81% |
| Kedai Mesra Sales | Linear Regression | 22,529.22 | 32,794.26 | 8.17% |

The V2 enhancement adds context to forecast outputs without changing the original predictions or accuracy. It introduces a small execution-time overhead due to the additional calculations.

### Week 7 artefacts

| File | Description |
|---|---|
| `src/ai_service_v2.py` | V2 explainable forecasting service |
| `config/week7_v2_bundle.json` | V2 integration bundle |
| `docs/week7_v2_report.md` | Week 7 implementation, testing, and evaluation report |

