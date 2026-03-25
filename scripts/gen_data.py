import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

CATEGORIES = ["Electronics", "Home", "Clothing", "Sports", "Books", "Toys"]
REASONS = ["defective", "wrong_item", "changed_mind", "damaged", "other"]


def gen_products(n=80):
    RAW.mkdir(parents=True, exist_ok=True)
    with open(RAW / "products.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["product_id", "name", "category", "price"])
        for i in range(1, n + 1):
            cat = random.choice(CATEGORIES)
            price = round(random.uniform(5.99, 199.99), 2)
            w.writerow([f"P{i:04d}", f"Product {i}", cat, price])


def gen_customers(n=250):
    regions = ["North", "South", "East", "West", "Central"]
    with open(RAW / "customers.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["customer_id", "name", "region"])
        for i in range(1, n + 1):
            w.writerow([100 + i, f"Customer {i}", random.choice(regions)])


def gen_orders(n=1200, products=80, customers=250):
    base = datetime(2025, 1, 1)
    with open(RAW / "orders.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["order_id", "customer_id", "product_id", "quantity", "amount", "order_date"])
        for i in range(1, n + 1):
            days = random.randint(0, 90)
            dt = base + timedelta(days=days)
            pid = random.randint(1, products)
            qty = random.randint(1, 5)
            price = round(random.uniform(5.99, 199.99), 2)
            amount = round(qty * price, 2)
            w.writerow([i, 100 + random.randint(1, customers), f"P{pid:04d}", qty, amount, dt.strftime("%Y-%m-%d")])


def gen_returns(n=150, max_order=1200):
    base = datetime(2025, 1, 1)
    order_ids = random.sample(range(1, max_order + 1), min(n, max_order))
    with open(RAW / "returns.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["return_id", "order_id", "return_date", "reason"])
        for i, oid in enumerate(order_ids, 1):
            days = random.randint(30, 120)
            dt = base + timedelta(days=days)
            w.writerow([i, oid, dt.strftime("%Y-%m-%d"), random.choice(REASONS)])


if __name__ == "__main__":
    gen_products()
    gen_customers()
    gen_orders()
    gen_returns()
    print("Generated: products(80), customers(250), orders(1200), returns(150)")
