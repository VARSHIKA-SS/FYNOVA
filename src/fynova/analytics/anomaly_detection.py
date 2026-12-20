
import pandas as pd


def detect_revenue_anomalies(
    monthly_sales: pd.DataFrame,
) -> pd.DataFrame:
    """Detect unusual revenue using the IQR statistical method."""

    required = ["Month", "Revenue", "Is_Complete_Month"]

    missing = [c for c in required if c not in monthly_sales.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    result = monthly_sales.copy()

    complete = result[result["Is_Complete_Month"]].copy()

    if len(complete) < 4:
        raise ValueError("At least four complete months are required.")

    q1 = complete["Revenue"].quantile(0.25)
    q3 = complete["Revenue"].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    result["Anomaly_Status"] = "Not Evaluated"
    result["Anomaly_Type"] = "None"

    result.loc[complete.index, "Anomaly_Status"] = "Normal"

    low = (
        result["Is_Complete_Month"]
        & (result["Revenue"] < lower_bound)
    )

    high = (
        result["Is_Complete_Month"]
        & (result["Revenue"] > upper_bound)
    )

    result.loc[low, "Anomaly_Status"] = "Anomaly"
    result.loc[low, "Anomaly_Type"] = "Unusual Revenue Drop"

    result.loc[high, "Anomaly_Status"] = "Anomaly"
    result.loc[high, "Anomaly_Type"] = "Unusual Revenue Spike"

    result["Lower_Bound"] = lower_bound
    result["Upper_Bound"] = upper_bound

    return result
