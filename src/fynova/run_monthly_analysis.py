
from fynova.preprocessing.cleaning import clean_retail_dataset
from fynova.ingestion.loader import DataLoader
from fynova.analytics.monthly_sales_analysis import calculate_monthly_sales
from fynova.analytics.sales_insights import generate_sales_insights
from fynova.analytics.anomaly_detection import detect_revenue_anomalies

loader = DataLoader("data/processed")

dataset = loader.load_dataset("online_retail_ii.csv")

cleaned_data, cleaning_report = clean_retail_dataset(dataset)

monthly_sales = calculate_monthly_sales(cleaned_data)

print("\n========== FYNOVA MONTHLY SALES INTELLIGENCE ==========\n")

print(monthly_sales.to_string(index=False))

print("\n========== HIGHEST REVENUE MONTH ==========\n")

best_month = monthly_sales.loc[monthly_sales["Revenue"].idxmax()]

print(best_month)
print("\n========== FYNOVA BUSINESS INSIGHTS ==========\n")

insights = generate_sales_insights(monthly_sales)

for number, insight in enumerate(insights, start=1):
    print(f"{number}. {insight}")
print("\n========== FYNOVA ANOMALY DETECTION ==========\n")

anomalies = detect_revenue_anomalies(monthly_sales)

print(
    anomalies[
        [
            "Month",
            "Revenue",
            "Anomaly_Status",
            "Anomaly_Type",
        ]
    ].to_string(index=False)
)