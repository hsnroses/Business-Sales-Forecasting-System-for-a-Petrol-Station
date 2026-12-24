import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import numpy as np
import pandas as pd
from unittest.mock import patch

from src.ai_service import forecast_sales

# Valid sample data
valid_data = pd.DataFrame({
    "Month": pd.date_range("2025-01-01", periods=6, freq="MS"),
    "Actual_RM": [100000, 110000, 105000, 120000, 115000, 125000]
})

# Test invalid forecasting outputs
test_cases = {
    "NaN prediction": np.nan,
    "Infinite prediction": np.inf,
    "Negative prediction": -5000
}

results = []

for test_name, invalid_prediction in test_cases.items():

    try:
        # Force the forecasting model to produce an invalid output
        with patch("src.ai_service.np.linalg.lstsq") as mock_model:
            mock_model.return_value = (
                np.array([invalid_prediction, 0, 0]),
                None,
                None,
                None
            )

            forecast_sales(valid_data, "Kedai Mesra Sales")

        status = "FAIL"
        message = "Invalid prediction was accepted."

    except ValueError as error:
        status = "PASS"
        message = str(error)

    results.append({
        "Test": test_name,
        "Status": status,
        "Message": message
    })

results_df = pd.DataFrame(results)

print("\n===== WEEK 6 OUTPUT VALIDATION RESULTS =====")
print(results_df.to_string(index=False))

print("\nPassed:", (results_df["Status"] == "PASS").sum())
print("Failed:", (results_df["Status"] == "FAIL").sum())

results_df.to_csv(
    "evaluation/week6_output_validation_results.csv",
    index=False
)

print("\nOutput validation results saved successfully.")