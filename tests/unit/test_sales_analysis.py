import pandas as pd
import pytest

from fynova.analytics.sales_analysis import calculate_sales_metrics


def test_sales_and_unvalued_adjustments():
    dataset = pd.DataFrame({
        "Invoice": ["100", "101", "C102", "103"],
        "Quantity": [2, -3, 4, 1],
        "Price": [5.0, 0.0, 10.0, 0.0],
    })

    metrics = calculate_sales_metrics(dataset)

    assert metrics["gross_sales"] == 10.0
    assert metrics["returns_value"] == 0.0
    assert metrics["net_sales"] == 10.0
    assert metrics["cancelled_records"] == 1
    assert metrics["sales_records"] == 1
    assert metrics["invalid_sales_records"] == 1
    assert metrics["return_records"] == 1
    assert metrics["unvalued_adjustment_records"] == 1


def test_valid_return_value():
    dataset = pd.DataFrame({
        "Invoice": ["100", "101"],
        "Quantity": [5, -2],
        "Price": [10.0, 4.0],
    })

    metrics = calculate_sales_metrics(dataset)

    assert metrics["gross_sales"] == 50.0
    assert metrics["returns_value"] == 8.0
    assert metrics["net_sales"] == 42.0
    assert metrics["valued_return_records"] == 1


def test_missing_required_column():
    dataset = pd.DataFrame({
        "Invoice": ["100"],
        "Quantity": [2],
    })

    with pytest.raises(ValueError):
        calculate_sales_metrics(dataset)