
import pandas as pd


def calculate_sales_metrics(dataset: pd.DataFrame) -> dict:
    """Calculate sales, valued returns, and unvalued adjustments."""

    required_columns = ["Invoice", "Quantity", "Price"]

    for column in required_columns:
        if column not in dataset.columns:
            raise ValueError(f"Missing required column: {column}")

    # Rule 1: Identify cancelled invoices
    cancelled = (
        dataset["Invoice"]
        .astype(str)
        .str.startswith("C")
    )

    active_data = dataset.loc[~cancelled].copy()

    # Rule 2: Identify sales and return records
    sales_rows = active_data["Quantity"] > 0
    return_rows = active_data["Quantity"] < 0

    # Rule 3: Identify valid sales with positive prices
    valid_sales = sales_rows & (active_data["Price"] > 0)

    invalid_sales = sales_rows & (active_data["Price"] <= 0)

    # Rule 4: Calculate gross sales
    gross_sales = (
        active_data.loc[valid_sales, "Quantity"]
        * active_data.loc[valid_sales, "Price"]
    ).sum()

    # Rule 5: Separate valued returns from unvalued adjustments
    valued_returns = return_rows & (active_data["Price"] > 0)

    unvalued_adjustments = return_rows & (active_data["Price"] <= 0)

    # Rule 6: Calculate only returns with valid positive prices
    returns_value = (
        active_data.loc[valued_returns, "Quantity"].abs()
        * active_data.loc[valued_returns, "Price"]
    ).sum()

    # Rule 7: Calculate net sales
    net_sales = gross_sales - returns_value

    # Rule 8: Count records with zero quantity
    zero_quantity_records = active_data["Quantity"] == 0

    return {
        "gross_sales": round(float(gross_sales), 2),
        "returns_value": round(float(returns_value), 2),
        "net_sales": round(float(net_sales), 2),

        "cancelled_records": int(cancelled.sum()),
        "sales_records": int(valid_sales.sum()),
        "invalid_sales_records": int(invalid_sales.sum()),

        "return_records": int(return_rows.sum()),
        "valued_return_records": int(valued_returns.sum()),
        "unvalued_adjustment_records": int(
            unvalued_adjustments.sum()
        ),

        "zero_quantity_records": int(
            zero_quantity_records.sum()
        ),

        "total_records": len(dataset),
    }
