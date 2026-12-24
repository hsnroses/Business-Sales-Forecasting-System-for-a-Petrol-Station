
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from src.ai_service import validate_input

# Valid sample data
valid_data = pd.DataFrame({
    "Month": pd.date_range("2025-01-01", periods=6, freq="MS"),
    "Actual_RM": [100000, 110000, 105000, 120000, 115000, 125000]
})

# Security test cases
test_cases = {
    "Empty DataFrame": pd.DataFrame(),

    "Missing required column": pd.DataFrame({
        "Month": pd.date_range("2025-01-01", periods=6, freq="MS")
    }),

    "Invalid date format": valid_data.assign(
        Month=["invalid"] * 6
    ),

    "Non-numeric sales": valid_data.assign(
        Actual_RM=["invalid"] * 6
    ),

    "Infinite sales": valid_data.assign(
        Actual_RM=[100000, 110000, float("inf"), 120000, 115000, 125000]
    ),

    "Invalid date format (not month start)": valid_data.assign(
    Month=[
        "2025-01-02",
        "2025-02-01",
        "2025-03-01",
        "2025-04-01",
        "2025-05-01",
        "2025-06-01"
    ]
)}

results = []

for test_name, test_data in test_cases.items():
    try:
        validate_input(test_data, "Fuel Sales")
        status = "FAIL"
        message = "Invalid input was accepted."

    except (ValueError, TypeError) as error:
        status = "PASS"
        message = str(error)

    results.append({
        "Test": test_name,
        "Status": status,
        "Message": message
    })

results_df = pd.DataFrame(results)

print("\n===== WEEK 6 SECURITY TEST RESULTS =====")
print(results_df.to_string(index=False))

print("\nPassed:", (results_df["Status"] == "PASS").sum())
print("Failed:", (results_df["Status"] == "FAIL").sum())

output_path = PROJECT_ROOT / "evaluation" / "week6_security_tests.csv"

results_df.to_csv(output_path, index=False)

print(f"\nSecurity test results saved to: {output_path}")

print("\nSecurity test results saved successfully.")