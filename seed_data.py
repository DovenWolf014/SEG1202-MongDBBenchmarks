import time
from datetime import datetime, timedelta
import numpy as np
from faker import Faker
from pymongo import MongoClient

RNG = np.random.default_rng(42)
Faker.seed(42)
fake = Faker()

CLIENT = MongoClient("mongodb://localhost:27017/")
DB = CLIENT["seg2102_bench"]

# Fixed pools for fast generation at 1M scale
STATUSES = np.array(["delivered", "shipped", "paid", "pending", "refunded"])
STATUS_PROBS = np.array([0.55, 0.19, 0.14, 0.11, 0.01])
CATEGORIES = np.array(["electronics", "clothing", "home", "books", "beauty", "sports"])
CUSTOMER_POOL = np.array([fake.name() for _ in range(500)])
BASE_DATE = datetime(2025, 1, 1)

def make_batch(start_id, batch_size):
    statuses = RNG.choice(STATUSES, size=batch_size, p=STATUS_PROBS)
    categories = RNG.choice(CATEGORIES, size=batch_size)
    customers = RNG.choice(CUSTOMER_POOL, size=batch_size)
    amounts = np.round(RNG.uniform(0.0, 1000.0, size=batch_size), 2)
    quantities = RNG.integers(1, 10, size=batch_size)
    day_offsets = RNG.integers(0, 365, size=batch_size)
    sec_offsets = RNG.integers(0, 86400, size=batch_size)

    docs = []
    for i in range(batch_size):
        docs.append({
            "order_id": start_id + i,
            "customer_name": str(customers[i]),
            "status": str(statuses[i]),
            "category": str(categories[i]),
            "amount": float(amounts[i]),
            "quantity": int(quantities[i]),
            "created_at": BASE_DATE + timedelta(days=int(day_offsets[i]), seconds=int(sec_offsets[i])),
            "items": [{"sku": f"SKU-{int(quantities[i])*10}", "qty": int(quantities[i])}]
        })
    return docs

def load_collection(col_name, total_docs, batch_size=10_000):
    DB.drop_collection(col_name)
    col = DB[col_name]
    t0 = time.perf_counter()
    for start in range(0, total_docs, batch_size):
        size = min(batch_size, total_docs - start)
        col.insert_many(make_batch(start, size), ordered=False)
    elapsed = time.perf_counter() - t0
    print(f"Loaded {col_name}: {total_docs:,} docs in {elapsed:.2f}s ({total_docs/elapsed:,.0f} docs/sec)")

if __name__ == "__main__":
    for size in [100_000, 500_000, 1_000_000]:
        load_collection(f"orders_{size}", size)