import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.ai_service_v2 import forecast_sales_v2

FILE_PATH = "data/raw/petrol_station_forecasting_data.xlsx"


def main():
    print("WEEK 7 - V2 EXPLAINABLE FORECAST TEST")
    print("=" * 50)

    # Prepare Fuel Sales data
    fuel = pd.read_excel(FILE_PATH, sheet_name="Fuel_Product")

    fuel_monthly = (
        fuel.groupby("Month", as_index=False)["Amount_RM"]
        .sum()
        .rename(columns={"Amount_RM": "Actual_RM"})
    )

    # Prepare Kedai Mesra Sales data
    kedai = pd.read_excel(FILE_PATH, sheet_name="Kedai_Mesra_Sales")

    kedai_monthly = kedai[["Month", "Total_Sales_RM"]].rename(
        columns={"Total_Sales_RM": "Actual_RM"}
    )

    # Run V2 forecasts
    datasets = [
        ("Fuel Sales", fuel_monthly),
        ("Kedai Mesra Sales", kedai_monthly)
    ]

    for category, data in datasets:
        result = forecast_sales_v2(data, category)

        print(f"\nCategory: {result['category']}")
        print(f"Model: {result['model']}")
        print(f"Forecast Month: {result['forecast_month']}")
        print(f"Predicted Sales: RM{result['predicted_sales_rm']:,.2f}")
        print(f"Previous Actual: RM{result['previous_actual_sales_rm']:,.2f}")
        print(f"Difference: RM{result['difference_rm']:,.2f}")

        percentage = result["percentage_change"]

        if percentage is None:
            print("Percentage Change: N/A")
        else:
            print(f"Percentage Change: {percentage:.2f}%")

        print(f"Trend: {result['trend']}")
        print(f"Explanation: {result['explanation']}")

    print("\n" + "=" * 50)
    print("V2 TEST COMPLETED")


if __name__ == "__main__":
    main()
