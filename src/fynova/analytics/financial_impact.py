from fynova.ingestion.loader import DataLoader
from fynova.preprocessing.cleaning import clean_retail_dataset
from fynova.analytics.sales_analysis import calculate_sales_metrics
from fynova.analytics.report_generator import (
    generate_financial_impact_report,
)

loader = DataLoader("data/processed")
dataset = loader.load_dataset("online_retail_ii.csv")

cleaned_dataset, cleaning_report = clean_retail_dataset(dataset)


raw_metrics = calculate_sales_metrics(dataset)
cleaned_metrics = calculate_sales_metrics(cleaned_dataset)


print("\n========== RAW FINANCIAL METRICS ==========")

for metric, value in raw_metrics.items():
    print(f"{metric}: {value}")


print("\n========== CLEANED FINANCIAL METRICS ==========")

for metric, value in cleaned_metrics.items():
    print(f"{metric}: {value}")


print("\n========== FINANCIAL IMPACT ==========")

print(
    "Net sales difference:",
    round(
        cleaned_metrics["net_sales"] - raw_metrics["net_sales"],
        2
    )
)

print(
    "Records removed:",
    len(dataset) - len(cleaned_dataset)
)

print("\n========== ANALYSIS COMPLETE ==========")
print("\n========== CLEANING BREAKDOWN ==========")

for metric, value in cleaning_report.items():
    print(f"{metric}: {value}")

print("\n========== FINANCIAL IMPACT SUMMARY ==========")

sales_difference = (
    raw_metrics["gross_sales"]
    - cleaned_metrics["gross_sales"]
)

impact_percentage = (
    sales_difference / raw_metrics["gross_sales"] * 100
)

print("Sales reduction:", round(sales_difference, 2))
print("Sales impact percentage:", round(impact_percentage, 2), "%")
print("Records before:", len(dataset))
print("Records after:", len(cleaned_dataset))
print("Records removed:", len(dataset) - len(cleaned_dataset))
print("\n========== REPORT GENERATION ==========")

report_path = generate_financial_impact_report(
    raw_metrics=raw_metrics,
    cleaned_metrics=cleaned_metrics,
    cleaning_report=cleaning_report,
)

print("Financial impact report generated:", report_path)
print("\nREPORT GENERATION COMPLETE")