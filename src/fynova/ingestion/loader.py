
from pathlib import Path

import pandas as pd


class DataLoader:
    """Load datasets from files for FYNOVA analytics."""

    def __init__(self, data_directory: str = "data/raw"):
        self.data_directory = Path(data_directory)

    def load_dataset(self, filename: str) -> pd.DataFrame:
        """Load CSV or Excel datasets."""

        file_path = self.data_directory / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        extension = file_path.suffix.lower()

        if extension == ".csv":
            dataset = pd.read_csv(file_path)

        elif extension == ".xlsx":
            dataset = pd.read_excel(file_path)

        else:
            raise ValueError(
                "Supported formats: CSV and XLSX."
            )

        if dataset.empty:
            raise ValueError("Dataset contains no records.")

        return dataset
