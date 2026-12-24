
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd


# Locate the project configuration file
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config" / "integration_configs_v1.json"


def load_config():
    """Load forecasting settings from the JSON configuration."""

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_input(data, category):
    """Validate monthly sales data before forecasting."""

    config = load_config()
    selected_models = config["models"]

    if category not in selected_models:
        raise ValueError("Invalid sales category.")

    if not isinstance(data, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")

    if data.empty:
        raise ValueError("Input data cannot be empty.")

    required_columns = ["Month", "Actual_RM"]

    if not all(column in data.columns for column in required_columns):
        raise ValueError("Missing required columns.")

    df = data[required_columns].copy()

    df["Month"] = pd.to_datetime(df["Month"], errors="coerce")
    df["Actual_RM"] = pd.to_numeric(
        df["Actual_RM"], errors="coerce"
    )

    if df.isnull().any().any():
        raise ValueError("Missing or invalid values detected.")

    if not np.isfinite(df["Actual_RM"]).all():
        raise ValueError("Sales values must be finite.")

    if (df["Actual_RM"] < 0).any():
        raise ValueError("Negative sales values are not allowed.")

    if df["Month"].duplicated().any():
        raise ValueError("Duplicate monthly records detected.")

    if not df["Month"].dt.is_month_start.all():
        raise ValueError("Dates must represent the first day of each month.")

    df = df.sort_values("Month").reset_index(drop=True)

    expected_months = pd.date_range(
        start=df["Month"].iloc[0],
        periods=len(df),
        freq="MS"
    )

    if not df["Month"].equals(pd.Series(expected_months)):
        raise ValueError("Monthly records must be consecutive.")

    return df


def forecast_sales(data, category):
    """Generate a one-month-ahead sales forecast."""

    start_time = time.perf_counter()

    df = validate_input(data, category)

    config = load_config()

    model_name = config["models"][category]["selected_model"]

    if model_name == "Naive":

        # Use the previous month's actual sales
        prediction = float(df["Actual_RM"].iloc[-1])

    elif model_name == "Linear Regression":

        if len(df) < 2:
            raise ValueError(
                "At least two months of data are required."
            )

        # Use the same features as Topic 5
        X = pd.DataFrame({
            "Month_Number": np.arange(1, len(df) + 1),
            "Month_Of_Year": df["Month"].dt.month.to_numpy()
        })

        y = df["Actual_RM"].to_numpy()

        # Fit Linear Regression using NumPy
        X_matrix = np.column_stack([
            np.ones(len(X)),
            X["Month_Number"].to_numpy(),
            X["Month_Of_Year"].to_numpy()
        ])

        coefficients, _, _, _ = np.linalg.lstsq(
            X_matrix, y, rcond=None
        )

        next_month = df["Month"].iloc[-1] + pd.DateOffset(months=1)

        next_X = np.array([
            1,
            len(df) + 1,
            next_month.month
        ])

        prediction = float(next_X @ coefficients)

    else:
        raise ValueError("Unsupported forecasting model.")

    # Validate forecasting output
    if not np.isfinite(prediction):
        raise ValueError("Prediction is not a finite number.")

    if prediction < 0:
        raise ValueError("Negative prediction is not allowed.")

    next_month = df["Month"].iloc[-1] + pd.DateOffset(months=1)

    execution_time = time.perf_counter() - start_time

    return {
        "status": "PASS",
        "category": category,
        "model": model_name,
        "forecast_month": next_month.strftime("%Y-%m-%d"),
        "predicted_sales_rm": round(prediction, 2),
        "currency": config["output"]["currency"],
        "historical_records": len(df),
        "execution_time_seconds": round(execution_time, 6)
    }
