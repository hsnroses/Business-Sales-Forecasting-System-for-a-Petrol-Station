
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.ai_service_v2 import forecast_sales_v2

results = []


def check(name, passed):
    status = "PASS" if passed else "FAIL"
    results.append({"test": name, "status": status})
    print(f"{name}: {status}")


def expect_rejection(name, data, category):
    try:
        forecast_sales_v2(data, category)
        check(name, False)
    except (ValueError, TypeError):
        check(name, True)


def main():
    print("\nWEEK 7 - V2 INTEGRATION AND VALIDATION TESTS")
    print("=" * 55)

    valid_data = pd.DataFrame({
        "Month": pd.to_datetime([
            "2026-08-01",
            "2026-09-01",
            "2026-10-01"
        ]),
        "Actual_RM": [200.0, 220.0, 242.0]
    })

    # Valid input
    result = forecast_sales_v2(valid_data, "Fuel Sales")
    check(
        "Valid input accepted",
        result["status"] == "PASS"
    )

    # Original forecast remains unchanged for Naive
    check(
        "Original Naive forecast preserved",
        result["predicted_sales_rm"] == 242.0
    )

    # Previous actual is correct
    check(
        "Previous actual retrieved correctly",
        result["previous_actual_sales_rm"] == 242.0
    )

    # Unsorted data
    unsorted_data = valid_data.iloc[::-1].reset_index(drop=True)
    unsorted_result = forecast_sales_v2(unsorted_data, "Fuel Sales")

    check(
        "Unsorted records handled correctly",
        unsorted_result["previous_actual_sales_rm"] == 242.0
        and unsorted_result["predicted_sales_rm"] == 242.0
    )

    # Invalid inputs
    expect_rejection(
        "Empty input rejected",
        pd.DataFrame(),
        "Fuel Sales"
    )

    expect_rejection(
        "Missing column rejected",
        pd.DataFrame({"Month": pd.to_datetime(["2026-10-01"])}),
        "Fuel Sales"
    )

    expect_rejection(
        "Negative sales rejected",
        pd.DataFrame({
            "Month": pd.to_datetime(["2026-10-01"]),
            "Actual_RM": [-100.0]
        }),
        "Fuel Sales"
    )

    expect_rejection(
        "Duplicate months rejected",
        pd.DataFrame({
            "Month": pd.to_datetime([
                "2026-09-01",
                "2026-09-01"
            ]),
            "Actual_RM": [100.0, 200.0]
        }),
        "Fuel Sales"
    )

    expect_rejection(
        "Invalid category rejected",
        valid_data,
        "Invalid Category"
    )

    # Save results
    output = pd.DataFrame(results)
    output_path = (
        PROJECT_ROOT / "evaluation" / "week7_integration_results.csv"
    )
    output.to_csv(output_path, index=False)

    passed = (output["status"] == "PASS").sum()
    failed = (output["status"] == "FAIL").sum()

    print("\n" + "=" * 55)
    print(f"Total tests: {len(results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Results saved to: {output_path}")

    if failed:
        raise SystemExit("Some integration tests failed.")


if __name__ == "__main__":
    main()
