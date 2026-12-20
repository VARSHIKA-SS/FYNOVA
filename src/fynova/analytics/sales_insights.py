
import pandas as pd


def generate_sales_insights(
    monthly_sales: pd.DataFrame,
) -> list[str]:

    required = [
        "Month",
        "Revenue",
        "Orders",
        "Units_Sold",
        "Customers",
        "Revenue_Growth_Percent",
        "Is_Complete_Month",
    ]

    missing = [c for c in required if c not in monthly_sales.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if monthly_sales.empty:
        raise ValueError("Monthly sales data is empty.")

    data = monthly_sales.copy()
    complete = data[data["Is_Complete_Month"]].copy()

    if complete.empty:
        raise ValueError("No complete months available for comparison.")

    insights = []

    best = complete.loc[complete["Revenue"].idxmax()]
    worst = complete.loc[complete["Revenue"].idxmin()]

    insights.append(
        f"Highest complete-month revenue: {best['Month']} "
        f"({best['Revenue']:,.2f})."
    )

    insights.append(
        f"Lowest complete-month revenue: {worst['Month']} "
        f"({worst['Revenue']:,.2f})."
    )

    insights.append(
        f"Average revenue across {len(complete)} complete months: "
        f"{complete['Revenue'].mean():,.2f}."
    )

    insights.append(
        f"Observed revenue across all available months, "
        f"including partial periods: {data['Revenue'].sum():,.2f}."
    )

    growth = complete.dropna(subset=["Revenue_Growth_Percent"])

    if not growth.empty:
        strongest = growth.loc[growth["Revenue_Growth_Percent"].idxmax()]
        weakest = growth.loc[growth["Revenue_Growth_Percent"].idxmin()]

        insights.append(
            f"Strongest month-over-month growth: "
            f"{strongest['Revenue_Growth_Percent']:.2f}% "
            f"in {strongest['Month']}."
        )

        insights.append(
            f"Largest month-over-month decline: "
            f"{weakest['Revenue_Growth_Percent']:.2f}% "
            f"in {weakest['Month']}."
        )

    peak = complete.loc[complete["Customers"].idxmax()]

    insights.append(
        f"Highest customer activity: {peak['Month']} "
        f"({int(peak['Customers'])} customers)."
    )

    return insights
