from src.ai_service import forecast_sales, validate_input


def forecast_sales_v2(data, category):
    """
    Generate the original V1 forecast and enhance it
    with previous-month sales comparison and explanation.
    """
    # Reuse V1 validation and chronological sorting.
    validated_data = validate_input(data, category)

    # Generate the original V1 forecast without changing its model.
    result = forecast_sales(validated_data, category)

    previous_actual = float(validated_data["Actual_RM"].iloc[-1])
    predicted_sales = float(result["predicted_sales_rm"])

    difference = predicted_sales - previous_actual

    if previous_actual == 0:
        percentage_change = None
    else:
        percentage_change = (difference / previous_actual) * 100

    if difference > 0:
        trend = "Increase"
        explanation = (
            "Forecasted sales are higher than the previous month's actual sales."
        )
    elif difference < 0:
        trend = "Decrease"
        explanation = (
            "Forecasted sales are lower than the previous month's actual sales."
        )
    else:
        trend = "No Change"
        explanation = (
            "Forecasted sales are the same as the previous month's actual sales."
        )

    result.update({
        "previous_actual_sales_rm": round(previous_actual, 2),
        "difference_rm": round(difference, 2),
        "percentage_change": (
            round(percentage_change, 2)
            if percentage_change is not None
            else None
        ),
        "trend": trend,
        "explanation": explanation,
    })

    return result
