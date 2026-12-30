"""Regression experiment: predict quantity from price relative to the product's training average."""
from data import read, clean

def fit(x, y):
    if len(x) < 2 or len(set(x)) < 2:
        raise ValueError("need at least 2 different x values")
    mx, my = sum(x) / len(x), sum(y) / len(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return slope, my - slope * mx

def mae(actual, pred):
    return sum(abs(a - p) for a, p in zip(actual, pred)) / len(actual)

def main():
    rows = sorted(clean(read("Sales.csv"), read("Products.csv")), key=lambda r: r["date"])
    cut = int(len(rows) * 0.8)
    train, test = rows[:cut], rows[cut:]
    prices = {}
    for r in train:
        prices.setdefault(r["product_id"], []).append(r["unit_price"])
    avg = {k: sum(v) / len(v) for k, v in prices.items()}  # training data only, no leakage
    x = lambda d: [r["unit_price"] / avg[r["product_id"]] for r in d]
    y = lambda d: [r["quantity"] for r in d]
    slope, icpt = fit(x(train), y(train))
    base = sum(y(train)) / len(train)
    print(f"Split: time-ordered 80/20, train={len(train)} test={len(test)}")
    print(f"Model: quantity = {icpt:.2f} + ({slope:.2f} * relative_price)")
    print(f"Test MAE, regression:    {mae(y(test), [icpt + slope * v for v in x(test)]):.2f} units")
    print(f"Test MAE, mean baseline: {mae(y(test), [base] * len(test)):.2f} units")

if __name__ == "__main__":
    main()
