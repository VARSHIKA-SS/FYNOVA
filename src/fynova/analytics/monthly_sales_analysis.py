
import pandas as pd


def calculate_monthly_sales(
    dataset: pd.DataFrame,
) -> pd.DataFrame:
    """Calculate monthly sales performance metrics."""

    required_columns = [
        "Invoice",
        "InvoiceDate",
        "Quantity",
        "Price",
        "Customer ID",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in dataset.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    data = dataset.copy()

    data["InvoiceDate"] = pd.to_datetime(
        data["InvoiceDate"], errors="coerce"
    )

    # Keep valid, valued sales transactions
    sales = data[
        (data["Quantity"] > 0)
        & (data["Price"] > 0)
        & data["InvoiceDate"].notna()
    ].copy()

    if sales.empty:
        raise ValueError("No valid sales transactions found.")

    sales["Revenue"] = sales["Quantity"] * sales["Price"]

    sales["Month"] = sales["InvoiceDate"].dt.to_period("M")

    monthly = sales.groupby("Month").agg(
        Revenue=("Revenue", "sum"),
        Orders=("Invoice", "nunique"),
        Units_Sold=("Quantity", "sum"),
        Customers=("Customer ID", "nunique"),
    ).reset_index()

    # Determine calendar-month completeness
    first_date = sales["InvoiceDate"].min().date()
    last_date = sales["InvoiceDate"].max().date()

    monthly["Is_Complete_Month"] = monthly["Month"].apply(
        lambda month: (
            first_date <= month.start_time.date()
            and last_date >= month.end_time.date()
        )
    )

    # Calculate growth only between complete months
    monthly["Revenue_Growth_Percent"] = float("nan")

    complete_mask = monthly["Is_Complete_Month"]

    monthly.loc[
        complete_mask, "Revenue_Growth_Percent"
    ] = (
        monthly.loc[complete_mask, "Revenue"]
        .pct_change() * 100
    )

    return monthly
