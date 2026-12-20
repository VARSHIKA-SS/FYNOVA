import pandas as pd
import pytest

from fynova.analytics.anomaly_detection import (
    detect_revenue_anomalies,
)


def test_detects_unusual_revenue_spike():
    data = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr"],
        "Revenue": [100, 110, 105, 1000],
        "Is_Complete_Month": [True, True, True, True],
    })

    result = detect_revenue_anomalies(data)

    assert result.iloc[3]["Anomaly_Status"] == "Anomaly"
    assert result.iloc[3]["Anomaly_Type"] == "Unusual Revenue Spike"


def test_incomplete_month_is_not_evaluated():
    data = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
        "Revenue": [100, 110, 105, 1000, 5000],
        "Is_Complete_Month": [True, True, True, True, False],
    })

    result = detect_revenue_anomalies(data)

    assert result.iloc[4]["Anomaly_Status"] == "Not Evaluated"


def test_requires_at_least_four_complete_months():
    data = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar"],
        "Revenue": [100, 110, 105],
        "Is_Complete_Month": [True, True, True],
    })

    with pytest.raises(ValueError):
        detect_revenue_anomalies(data)