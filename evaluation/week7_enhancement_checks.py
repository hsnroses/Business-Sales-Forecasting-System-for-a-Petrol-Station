
import sys
from pathlib import Path
from unittest.mock import patch

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.ai_service import forecast_sales
from src.ai_service_v2 import forecast_sales_v2

FILE_PATH = PROJECT_ROOT / "data/raw/petrol_station_forecasting_data.xlsx"

results = []


def record_check(name, condition):
    status = "PASS" if condition else "FAIL"
    results.append({
        "check": name,
        "status": status
    })
    print(f"{name}: {status}")


def main():
    print("\nWEEK 7 - V2 ENHANCEMENT CHECKS")
    print("=" * 55)

    # Prepare datasets
    fuel = pd.read_excel(FILE_PATH, sheet_name="Fuel_Product")
    fuel = (
        fuel.groupby("Month", as_index=False)["Amount_RM"]
        .sum()
        .rename(columns={"Amount_RM": "Actual_RM"})
    )

    kedai = pd.read_excel(FILE_PATH, sheet_name="Kedai_Mesra_Sales")
    kedai = kedai[["Month", "Total_Sales_RM"]].rename(
        columns={"Total_Sales_RM": "Actual_RM"}
    )

    datasets = [
        ("Fuel Sales", fuel),
        ("Kedai Mesra Sales", kedai)
    ]

    # Check 1: V1 and V2 forecast values are identical
    for category, data in datasets:
        v1 = forecast_sales(data, category)
        v2 = forecast_sales_v2(data, category)

        record_check(
            f"{category} - V1/V2 forecast preserved",
            v1["predicted_sales_rm"] == v2["predicted_sales_rm"]
        )

        record_check(
            f"{category} - Previous actual correct",
            round(v2["previous_actual_sales_rm"], 2)
            == round(data.sort_values("Month")["Actual_RM"].iloc[-1], 2)
        )

        expected_difference = (
            v2["predicted_sales_rm"]
            - v2["previous_actual_sales_rm"]
        )

        record_check(
            f"{category} - Difference calculation",
            v2["difference_rm"] == round(expected_difference, 2)
        )

        if v2["previous_actual_sales_rm"] != 0:
            expected_percentage = (
                expected_difference
                / v2["previous_actual_sales_rm"]
            ) * 100

            record_check(
                f"{category} - Percentage calculation",
                v2["percentage_change"] == round(expected_percentage, 2)
            )

    # Check 2: Zero previous actual sales
    dummy_data = pd.DataFrame({
        "Month": pd.to_datetime(["2026-09-01", "2026-10-01"]),
        "Actual_RM": [100.0, 0.0]
    })

    fake_v1_result = {
        "status": "PASS",
        "category": "Fuel Sales",
        "model": "Naive",
        "forecast_month": "2026-11-01",
        "predicted_sales_rm": 0.0,
        "currency": "MYR",
        "historical_records": 2,
        "execution_time_seconds": 0.001
    }

    with patch(
        "src.ai_service_v2.forecast_sales",
        return_value=fake_v1_result.copy()
    ):
        zero_result = forecast_sales_v2(dummy_data, "Fuel Sales")

    record_check(
        "Zero previous actual - no division error",
        zero_result["percentage_change"] is None
    )

    record_check(
        "Zero previous actual - trend handled",
        zero_result["trend"] == "No Change"
    )

    # Save results
    output = pd.DataFrame(results)
    output_path = PROJECT_ROOT / "evaluation" / "week7_enhancement_checks.csv"
    output.to_csv(output_path, index=False)

    print("\n" + "=" * 55)
    print(f"Total checks: {len(results)}")
    print(f"Passed: {(output['status'] == 'PASS').sum()}")
    print(f"Failed: {(output['status'] == 'FAIL').sum()}")
    print(f"\nResults saved to: {output_path}")

    if (output["status"] == "FAIL").any():
        raise SystemExit("Some enhancement checks failed.")


if __name__ == "__main__":
    main()
