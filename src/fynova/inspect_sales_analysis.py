
from fynova.ingestion.loader import DataLoader
from fynova.analytics.sales_analysis import calculate_sales_metrics


# Load the processed retail dataset
loader = DataLoader("data/processed")

dataset = loader.load_dataset("online_retail_ii.csv")

print("Real dataset loaded!")
print("Dataset shape:", dataset.shape)


# Calculate sales metrics
results = calculate_sales_metrics(dataset)


# Display results
print("\n========== FYNOVA REAL SALES ANALYSIS ==========")

for metric, value in results.items():
    print(f"{metric}: {value}")

print("\n========== ANALYSIS COMPLETE ==========")
