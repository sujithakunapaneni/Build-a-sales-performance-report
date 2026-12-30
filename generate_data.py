"""Create synthetic (fictional) Sales.csv and Products.csv. Fixed seed, so output is repeatable."""
import csv, random
from datetime import date, timedelta

PRODUCTS = [("P01","Notebook","Stationery",60), ("P02","Pen Set","Stationery",120),
            ("P03","Water Bottle","Home",250), ("P04","Backpack","Accessories",900),
            ("P05","Desk Lamp","Home",650)]
REGIONS = ["North", "South", "East", "West"]

def write(name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def main():
    rng = random.Random(42)
    write("Products.csv", ["product_id","product","category"], [p[:3] for p in PRODUCTS])
    rows = []
    for i in range(60):
        pid, _, _, base = rng.choice(PRODUCTS)
        factor = rng.uniform(0.8, 1.2)
        # Assumed pattern: a higher relative price sells fewer units, plus noise
        qty = max(1, round(30 - 20 * factor + rng.gauss(0, 2)))
        day = date(2026, 1, 1) + timedelta(days=i * 3)
        rows.append([f"S{i+1:03}", day.isoformat(), pid, rng.choice(REGIONS), round(base * factor, 2), qty])
    write("Sales.csv", ["sale_id","date","product_id","region","unit_price","quantity"], rows)
    print(f"Wrote {len(rows)} sales and {len(PRODUCTS)} products")

if __name__ == "__main__":
    main()
