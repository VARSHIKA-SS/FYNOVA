
import pandas as pd


def profile_dataset(dataset: pd.DataFrame) -> dict:
    """Analyze basic data quality issues in a dataset."""

    report = {
        "total_records": len(dataset),
        "total_columns": len(dataset.columns),
        "missing_values": dataset.isnull().sum().to_dict(),
        "duplicate_records": int(dataset.duplicated().sum()),
        "non_positive_quantity": int(
            (dataset["Quantity"] <= 0).sum()
        ),
        "non_positive_price": int(
            (dataset["Price"] <= 0).sum()
        ),
        "cancelled_invoices": int(
            dataset["Invoice"].astype(str)
            .str.startswith("C").sum()
        ),
        "missing_customer_ids": int(
            dataset["Customer ID"].isnull().sum()
        ),
    }

    return report
