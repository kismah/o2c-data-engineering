import pandas as pd
import numpy as np
import os

os.makedirs("data/processed", exist_ok=True)

# Load
orders = pd.read_csv("data/raw/orders.csv", parse_dates=["order_date"])
materials = pd.read_csv("data/raw/materials.csv")

# Delivery
delivery = orders.copy()
delivery["delivery_date"] = delivery["order_date"] + pd.to_timedelta(
    np.random.randint(1, 5, len(delivery)), unit="D"
)

# Billing
billing = delivery.merge(materials, on="material_id")
billing["invoice_amount"] = billing["quantity"] * billing["price"]

# Payments
payments = billing.copy()
payments["payment_date"] = payments["delivery_date"] + pd.to_timedelta(
    np.random.randint(1, 10, len(payments)), unit="D"
)

# Save
delivery.to_csv("data/processed/delivery.csv", index=False)
billing.to_csv("data/processed/billing.csv", index=False)
payments.to_csv("data/processed/payments.csv", index=False)

print("✅ O2C pipeline executed")