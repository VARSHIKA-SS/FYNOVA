
import pandas as pd


def clean_retail_dataset(dataset: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean retail data using explicit business rules."""

    required_columns = [
        "Invoice",
        "Quantity",
        "Price",
        "Description",
        "Customer ID",
    ]

    for column in required_columns:
        if column not in dataset.columns:
            raise ValueError(f"Missing required column: {column}")

    cleaned = dataset.copy()

    report = {
        "records_before_cleaning": len(cleaned),
    }

    # Rule 1: Remove exact duplicate records
    duplicates = int(cleaned.duplicated().sum())

    cleaned = cleaned.drop_duplicates()

    report["exact_duplicates_removed"] = duplicates

    # Rule 2: Exclude cancelled invoices from sales analysis
    cancelled = (
        cleaned["Invoice"]
        .astype(str)
        .str.startswith("C")
    )

    report["cancelled_records_excluded"] = int(cancelled.sum())

    cleaned = cleaned.loc[~cancelled].copy()

    # Rule 3: Identify returns separately
    return_rows = cleaned["Quantity"] < 0

    # Rule 4: Identify invalid prices
    invalid_prices = cleaned["Price"] <= 0

    # Exclude invalid-price sales, but preserve return rows
    invalid_sales_prices = invalid_prices & ~return_rows

    report["invalid_price_sales_excluded"] = int(
        invalid_sales_prices.sum()
    )

    report["return_records_preserved"] = int(
        return_rows.sum()
    )

    report["returns_with_invalid_prices"] = int(
        (return_rows & invalid_prices).sum()
    )

    cleaned = cleaned.loc[~invalid_sales_prices].copy()

    # Rule 5: Preserve transactions with missing customer IDs
    report["missing_customer_ids_preserved"] = int(
        cleaned["Customer ID"].isnull().sum()
    )

    # Rule 6: Replace missing descriptions
    report["missing_descriptions_filled"] = int(
        cleaned["Description"].isnull().sum()
    )

    cleaned["Description"] = cleaned["Description"].fillna(
        "Unknown Product"
    )

    report["records_after_cleaning"] = len(cleaned)

    return cleaned, report
