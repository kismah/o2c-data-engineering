import pandas as pd
import numpy as np
import os

np.random.seed(42)

os.makedirs("data/raw", exist_ok=True)

# Customer Master
customers = pd.DataFrame({
    "customer_id": range(1, 101),
    "name": [f"Customer_{i}" for i in range(1, 101)],
    "region": np.random.choice(["North", "South", "East", "West"], 100)
})

# Material Master
materials = pd.DataFrame({
    "material_id": range(1, 51),
    "product": [f"Product_{i}" for i in range(1, 51)],
    "price": np.random.randint(100, 1000, 50)
})

# Orders
orders = pd.DataFrame({
    "order_id": range(1, 201),
    "customer_id": np.random.choice(customers.customer_id, 200),
    "material_id": np.random.choice(materials.material_id, 200),
    "quantity": np.random.randint(1, 10, 200),
    "order_date": pd.date_range(start="2025-01-01", periods=200)
})

# Save
customers.to_csv("data/raw/customers.csv", index=False)
materials.to_csv("data/raw/materials.csv", index=False)
orders.to_csv("data/raw/orders.csv", index=False)

print("✅ Raw data generated")