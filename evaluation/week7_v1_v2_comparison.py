
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.ai_service import forecast_sales
from src.ai_service_v2 import forecast_sales_v2

FILE_PATH = PROJECT_ROOT / "data/raw/petrol_station_forecasting_data.xlsx"

SELECTED_MODELS = {
    "Fuel Sales": "Naive",
    "Kedai Mesra Sales": "Linear Regression"
}


def load_datasets():
    fuel = pd.read_excel(FILE_PATH, sheet_name="Fuel_Product")
    fuel_monthly = (
        fuel.groupby("Month", as_index=False)["Amount_RM"]
        .sum()
        .rename(columns={"Amount_RM": "Actual_RM"})
    )

    kedai = pd.read_excel(FILE_PATH, sheet_name="Kedai_Mesra_Sales")
    kedai_monthly = kedai[["Month", "Total_Sales_RM"]].rename(
        columns={"Total_Sales_RM": "Actual_RM"}
    )

    fuel_monthly["Month"] = pd.to_datetime(fuel_monthly["Month"])
    kedai_monthly["Month"] = pd.to_datetime(kedai_monthly["Month"])

    return {
        "Fuel Sales": fuel_monthly.sort_values("Month").reset_index(drop=True),
        "Kedai Mesra Sales": kedai_monthly.sort_values("Month").reset_index(drop=True)
    }


def calculate_metrics(group, version):
    actual = group["actual_sales_rm"].to_numpy(dtype=float)
    predicted = group[f"{version}_forecast_rm"].to_numpy(dtype=float)

    return {
        "version": version.upper(),
        "mae_rm": round(float(np.mean(np.abs(actual - predicted))), 2),
        "rmse_rm": round(float(np.sqrt(np.mean((actual - predicted) ** 2))), 2),
        "mape_percent": round(
            float(np.mean(np.abs((actual - predicted) / actual)) * 100), 2
        ),
        "average_execution_time_seconds": round(
            float(group[f"{version}_execution_seconds"].mean()), 6
        )
    }


def main():
    print("\nWEEK 7 - V1 VS V2 EVALUATION")
    print("=" * 60)

    datasets = load_datasets()
    comparison_rows = []

    test_months = pd.date_range("2026-01-01", "2026-10-01", freq="MS")

    for category, df in datasets.items():
        print(f"\nEvaluating: {category}")

        for month in test_months:
            history = df[df["Month"] < month].copy()
            current = df[df["Month"] == month]

            if len(history) < 50 or len(current) != 1:
                raise ValueError(f"Invalid evaluation data for {category}, {month}")

            actual = float(current["Actual_RM"].iloc[0])

            # Run V1
            start = time.perf_counter()
            v1_result = forecast_sales(history, category)
            v1_time = time.perf_counter() - start

            # Run V2
            start = time.perf_counter()
            v2_result = forecast_sales_v2(history, category)
            v2_time = time.perf_counter() - start

            if v1_result["predicted_sales_rm"] != v2_result["predicted_sales_rm"]:
                raise ValueError("V1 and V2 forecast values do not match.")

            comparison_rows.append({
                "category": category,
                "model": SELECTED_MODELS[category],
                "month": month.strftime("%Y-%m"),
                "actual_sales_rm": round(actual, 2),
                "v1_forecast_rm": v1_result["predicted_sales_rm"],
                "v2_forecast_rm": v2_result["predicted_sales_rm"],
                "v1_absolute_error_rm": round(
                    abs(actual - v1_result["predicted_sales_rm"]), 2
                ),
                "v2_absolute_error_rm": round(
                    abs(actual - v2_result["predicted_sales_rm"]), 2
                ),
                "previous_actual_sales_rm": v2_result["previous_actual_sales_rm"],
                "difference_rm": v2_result["difference_rm"],
                "percentage_change": v2_result["percentage_change"],
                "trend": v2_result["trend"],
                "explanation": v2_result["explanation"],
                "v1_execution_seconds": v1_time,
                "v2_execution_seconds": v2_time
            })

    comparison = pd.DataFrame(comparison_rows)

    comparison_path = (
        PROJECT_ROOT / "evaluation" / "week7_v1_v2_comparison.csv"
    )
    comparison.to_csv(comparison_path, index=False)

    # Generate summary metrics for each category
    summary_rows = []

    for category, group in comparison.groupby("category"):
        for version in ["v1", "v2"]:
            summary_rows.append({
                "category": category,
                "model": SELECTED_MODELS[category],
                **calculate_metrics(group, version)
            })

    summary = pd.DataFrame(summary_rows)

    summary_path = (
        PROJECT_ROOT / "evaluation" / "week7_v1_v2_summary.csv"
    )
    summary.to_csv(summary_path, index=False)

    print("\nEVALUATION SUMMARY")
    print("=" * 60)
    print(summary.to_string(index=False))

    print("\nForecast preservation:")
    print(
        "All V1 and V2 forecasts identical:",
        (comparison["v1_forecast_rm"] == comparison["v2_forecast_rm"]).all()
    )

    print("\nTotal matched forecasts:", len(comparison))
    print("Comparison saved:", comparison_path)
    print("Summary saved:", summary_path)

    print("\nB2 EVALUATION COMPLETED")


if __name__ == "__main__":
    main()
