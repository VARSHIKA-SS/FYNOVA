
import pandas as pd


def calculate_sales_metrics(dataset: pd.DataFrame) -> dict:
    """Calculate gross sales, returns, and net sales."""

    # Step 1: Validate required columns
    required_columns = ["Quantity", "Price"]

    for column in required_columns:
        if column not in dataset.columns:
            raise ValueError(f"Missing required column: {column}")

    # Step 2: Calculate revenue for each transaction row
    revenue = dataset["Quantity"] * dataset["Price"]

    # Step 3: Separate sales and returns
    gross_sales = revenue[revenue > 0].sum()

    returns_value = abs(revenue[revenue < 0].sum())

    # Step 4: Calculate net sales
    net_sales = gross_sales - returns_value

    # Step 5: Return structured results
    return {
        "gross_sales": round(float(gross_sales), 2),
        "returns_value": round(float(returns_value), 2),
        "net_sales": round(float(net_sales), 2),
        "total_records": len(dataset)
    }
