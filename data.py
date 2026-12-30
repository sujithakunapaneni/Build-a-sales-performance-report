"""Load and validate the CSV files."""
import csv
from datetime import date

def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def clean(sales, products):
    """Join sales to the product dimension. Raise ValueError on bad input."""
    if not sales:
        raise ValueError("no sales rows")
    lookup = {p["product_id"]: p for p in products}
    if len(lookup) != len(products):
        raise ValueError("duplicate product_id in Products")
    seen, out = set(), []
    for r in sales:
        if r["sale_id"] in seen:
            raise ValueError(f"duplicate sale_id {r['sale_id']}")
        seen.add(r["sale_id"])
        if r["product_id"] not in lookup:
            raise ValueError(f"unknown product_id {r['product_id']}")
        price, qty = float(r["unit_price"]), int(r["quantity"])
        if not 0 < price < float("inf") or qty < 0:
            raise ValueError(f"invalid price or quantity in {r['sale_id']}")
        date.fromisoformat(r["date"])
        p = lookup[r["product_id"]]
        out.append({**r, "unit_price": price, "quantity": qty, "product": p["product"],
                    "category": p["category"], "revenue": round(price * qty, 2)})
    return out
