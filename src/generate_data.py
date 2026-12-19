"""Generate deterministic, synthetic order and inventory data for the demo."""
from pathlib import Path
import numpy as np
import pandas as pd

def main():
    rng = np.random.default_rng(42)
    n = 2500
    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    products = ["Laptop Stand", "Wireless Mouse", "Keyboard", "Monitor", "USB Hub",
                "Webcam", "Headset", "Docking Station"]
    regions = ["West", "North", "South", "East"]
    categories = {"Laptop Stand":"Accessories", "Wireless Mouse":"Accessories",
                  "Keyboard":"Accessories", "Monitor":"Displays", "USB Hub":"Accessories",
                  "Webcam":"Peripherals", "Headset":"Peripherals", "Docking Station":"Peripherals"}
    product = rng.choice(products, n)
    qty = rng.integers(1, 8, n)
    price_map = {"Laptop Stand":850, "Wireless Mouse":650, "Keyboard":1200,
                 "Monitor":9500, "USB Hub":900, "Webcam":2400,
                 "Headset":1800, "Docking Station":5200}
    price = np.array([price_map[p] for p in product], dtype=float)
    discount = rng.choice([0, .05, .10, .15], n, p=[.45, .25, .20, .10])
    order_date = rng.choice(dates, n)
    stock = rng.integers(5, 250, n)
    shipping_days = rng.integers(1, 9, n)
    scheduled_days = rng.choice([2, 3, 5, 7], n, p=[.25, .35, .25, .15])
    df = pd.DataFrame({
        "order_id": np.arange(10001, 10001+n),
        "order_date": pd.to_datetime(order_date),
        "region": rng.choice(regions, n),
        "product": product,
        "category": [categories[p] for p in product],
        "quantity": qty,
        "unit_price": price,
        "discount_pct": discount,
        "revenue": np.round(qty * price * (1-discount), 2),
        "inventory_on_hand": stock,
        "actual_shipping_days": shipping_days,
        "scheduled_shipping_days": scheduled_days
    })
    df["late_delivery"] = (df["actual_shipping_days"] > df["scheduled_shipping_days"]).astype(int)
    Path("data").mkdir(exist_ok=True)
    df.to_csv("data/supply_chain_orders.csv", index=False)
    print(f"Created {len(df):,} synthetic orders at data/supply_chain_orders.csv")

if __name__ == "__main__":
    main()
