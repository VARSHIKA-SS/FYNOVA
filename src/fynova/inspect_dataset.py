
from fynova.ingestion.loader import DataLoader

loader = DataLoader()

dataset = loader.load_dataset("online_retail_II.xlsx")

print("Dataset loaded successfully!")
print("Shape:", dataset.shape)

print("\nColumns:")
print(dataset.columns.tolist())

print("\nFirst 5 records:")
print(dataset.head())
