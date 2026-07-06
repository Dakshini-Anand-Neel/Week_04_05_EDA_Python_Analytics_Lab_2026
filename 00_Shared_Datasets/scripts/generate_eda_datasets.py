from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "raw"
PREPARED = BASE / "prepared"


def money(value: float) -> float:
    return round(value, 2)


def main() -> None:
    random.seed(20260704)
    RAW.mkdir(parents=True, exist_ok=True)
    PREPARED.mkdir(parents=True, exist_ok=True)

    regions = ["West", "South", "North", "East"]
    categories = ["Electronics", "Stationery", "Grocery", "Apparel", "Home"]
    channels = ["Store", "Online", "Partner"]
    products = {
        "Electronics": ["Keyboard", "Mouse", "USB Cable", "Headphones"],
        "Stationery": ["Notebook", "Pen Pack", "Marker", "Folder"],
        "Grocery": ["Tea", "Snacks", "Rice Pack", "Oil"],
        "Apparel": ["T-Shirt", "Cap", "Jacket", "Socks"],
        "Home": ["Bottle", "Lamp", "Organizer", "Mug"],
    }
    start = date(2026, 1, 1)
    rows = []
    for idx in range(1, 481):
        category = random.choice(categories)
        product = random.choice(products[category])
        region = random.choice(regions)
        channel = random.choice(channels)
        order_date = start + timedelta(days=random.randint(0, 179))
        quantity = random.randint(1, 12)
        unit_price = {
            "Electronics": random.uniform(250, 1800),
            "Stationery": random.uniform(20, 220),
            "Grocery": random.uniform(35, 650),
            "Apparel": random.uniform(120, 1300),
            "Home": random.uniform(80, 900),
        }[category]
        discount = random.choice([0, 0.02, 0.05, 0.08, 0.1, 0.15, 0.2])
        sales = quantity * unit_price * (1 - discount)
        cost_rate = random.uniform(0.55, 0.82)
        profit = sales * (1 - cost_rate)
        satisfaction = max(1, min(5, round(random.gauss(3.8 - discount * 2, 0.8), 1)))
        delivery_days = max(1, int(random.gauss(4.5, 1.8)))

        # Intentional data quality issues for student cleaning practice.
        if idx in [17, 88, 203]:
            quantity = ""
        if idx in [44, 177]:
            discount = ""
        if idx in [59, 319]:
            region = ""
        if idx in [111, 355]:
            profit = -abs(profit) * 2.5
        if idx in [121, 122]:
            product = "Mouse"
            category = "Electronics"
            quantity = 4
        if idx in [250, 251]:
            sales *= 8
            profit *= 8

        rows.append({
            "order_id": f"ORD-{idx:04d}",
            "order_date": order_date.isoformat(),
            "region": region,
            "category": category,
            "product": product,
            "channel": channel,
            "quantity": quantity,
            "unit_price": money(unit_price),
            "discount": discount,
            "sales": money(sales),
            "profit": money(profit),
            "delivery_days": delivery_days,
            "customer_satisfaction": satisfaction,
        })

    duplicate = rows[120].copy()
    duplicate["order_id"] = "ORD-DUP-0121"
    rows.append(duplicate)

    raw_file = RAW / "retail_operations_messy.csv"
    with raw_file.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    clean_rows = []
    for row in rows:
        if not row["region"] or row["quantity"] == "" or row["discount"] == "":
            continue
        clean_rows.append(row)

    clean_file = PREPARED / "retail_operations_clean_reference.csv"
    with clean_file.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(clean_rows[0].keys()))
        writer.writeheader()
        writer.writerows(clean_rows)

    print(f"Wrote {raw_file}")
    print(f"Wrote {clean_file}")


if __name__ == "__main__":
    main()
