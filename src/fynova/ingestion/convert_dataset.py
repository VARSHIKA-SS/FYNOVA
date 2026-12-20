
from pathlib import Path

from fynova.ingestion.loader import DataLoader


loader = DataLoader()

dataset = loader.load_dataset("online_retail_II.xlsx")

output_path = Path("data/processed/online_retail_ii.csv")

dataset.to_csv(output_path, index=False)

print("Dataset converted successfully!")
print("Records:", len(dataset))
print("Saved to:", output_path)
