"""Create KPI summaries and visualizations from generated order data."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def main():
    path = Path("data/supply_chain_orders.csv")
    if not path.exists():
        raise FileNotFoundError("Run python src/generate_data.py first.")
    df = pd.read_csv(path, parse_dates=["order_date"])
    out = Path("outputs")
    out.mkdir(exist_ok=True)

    kpis = {
        "total_orders": len(df),
        "total_revenue": round(df["revenue"].sum(), 2),
        "average_order_value": round(df["revenue"].mean(), 2),
        "units_sold": int(df["quantity"].sum()),
        "late_delivery_rate_pct": round(df["late_delivery"].mean()*100, 2),
    }
    pd.Series(kpis, name="value").to_csv(out / "kpi_summary.csv")
    monthly = (df.assign(month=df["order_date"].dt.to_period("M").astype(str))
                 .groupby("month", as_index=False)
                 .agg(revenue=("revenue", "sum"), orders=("order_id", "count")))
    monthly.to_csv(out / "monthly_performance.csv", index=False)
    product = (df.groupby(["product", "category"], as_index=False)
                 .agg(revenue=("revenue", "sum"), units=("quantity", "sum"))
                 .sort_values("revenue", ascending=False))
    product.to_csv(out / "product_performance.csv", index=False)
    region = (df.groupby("region", as_index=False)
                .agg(orders=("order_id", "count"),
                     late_delivery_rate=("late_delivery", "mean"),
                     revenue=("revenue", "sum")))
    region["late_delivery_rate_pct"] = (region.pop("late_delivery_rate")*100).round(2)
    region.to_csv(out / "regional_performance.csv", index=False)

    monthly.plot(x="month", y="revenue", kind="line", figsize=(11, 5), legend=False,
                 title="Monthly Revenue")
    plt.ylabel("Revenue")
    plt.xticks(rotation=60)
    plt.tight_layout()
    plt.savefig(out / "monthly_revenue.png", dpi=150)
    plt.close()
    print("KPI summary:", kpis)
    print(f"Saved summaries and chart to {out}/")

if __name__ == "__main__":
    main()
