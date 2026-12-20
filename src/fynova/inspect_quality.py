
from fynova.ingestion.loader import DataLoader
from fynova.preprocessing.data_quality import profile_dataset


loader = DataLoader()

dataset = loader.load_dataset("online_retail_II.xlsx")

report = profile_dataset(dataset)

print("\n========== FYNOVA DATA QUALITY REPORT ==========")

for key, value in report.items():
    print(f"\n{key}:")
    print(value)

print("\n========== REPORT COMPLETE ==========")
