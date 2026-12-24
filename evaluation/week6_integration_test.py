
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from src.ai_service import forecast_sales

# Dataset location
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "petrol_station_forecasting_data.xlsx"

# Load fuel data
fuel = pd.read_excel(
    DATA_PATH,
    sheet_name="Fuel_Product"
)

fuel["Month"] = pd.to_datetime(fuel["Month"])

fuel_monthly = (
    fuel.groupby("Month", as_index=False)["Amount_RM"]
    .sum()
    .rename(columns={"Amount_RM": "Actual_RM"})
)

# Load Kedai Mesra data
kedai = pd.read_excel(
    DATA_PATH,
    sheet_name="Kedai_Mesra_Sales"
)

kedai["Month"] = pd.to_datetime(kedai["Month"])

kedai_monthly = kedai[
    ["Month", "Total_Sales_RM"]
].rename(columns={"Total_Sales_RM": "Actual_RM"})

# Run forecasting service
results = []

for category, data in [
    ("Fuel Sales", fuel_monthly),
    ("Kedai Mesra Sales", kedai_monthly)
]:

    forecast = forecast_sales(data, category)

    results.append(forecast)

# Convert results into DataFrame
results_df = pd.DataFrame(results)

print("\n===== WEEK 6 INTEGRATION TEST RESULTS =====")
print(results_df.to_string(index=False))

# Save results
output_path = (
    PROJECT_ROOT
    / "evaluation"
    / "week6_integration_results.csv"
)

results_df.to_csv(output_path, index=False)

print(f"\nIntegration results saved to: {output_path}")
print("\nIntegration results saved successfully.")