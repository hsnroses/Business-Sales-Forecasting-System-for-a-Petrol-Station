import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from src.ai_service import forecast_sales

# Create valid sample monthly data
valid_data = pd.DataFrame({
    "Month": pd.date_range("2025-01-01", periods=6, freq="MS"),
    "Actual_RM": [100000, 110000, 105000, 120000, 115000, 125000]
})

# Define test cases
test_cases = {
    "Valid input": valid_data.copy(),

    "Missing sales value": valid_data.assign(
        Actual_RM=[100000, 110000, None, 120000, 115000, 125000]
    ),

    "Negative sales": valid_data.assign(
        Actual_RM=[100000, 110000, -5000, 120000, 115000, 125000]
    ),

    "Duplicate months": valid_data.assign(
        Month=[
            "2025-01-01", "2025-02-01", "2025-02-01",
            "2025-04-01", "2025-05-01", "2025-06-01"
        ]
    ),

    "Missing month": valid_data.drop(index=2).reset_index(drop=True),

    "Invalid category": valid_data.copy()
}

# Execute validation tests
results = []

for test_name, test_data in test_cases.items():

    try:
        if test_name == "Invalid category":
            forecast_sales(test_data, "Invalid Category")
        else:
            forecast_sales(test_data, "Fuel Sales")

        status = "PASS" if test_name == "Valid input" else "FAIL"
        message = "Input accepted."

    except ValueError as error:
        status = "PASS" if test_name != "Valid input" else "FAIL"
        message = str(error)

    results.append({
        "Test": test_name,
        "Status": status,
        "Message": message
    })

# Display results
results_df = pd.DataFrame(results)

print("\n===== WEEK 6 INPUT VALIDATION RESULTS =====")
print(results_df.to_string(index=False))

print("\nPassed:", (results_df["Status"] == "PASS").sum())
print("Failed:", (results_df["Status"] == "FAIL").sum())

results_df.to_csv(
    "evaluation/week6_validation_results.csv",
    index=False
)

print("\nValidation results saved successfully.")