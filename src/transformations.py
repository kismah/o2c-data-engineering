import pandas as pd

# Load
orders = pd.read_csv("data/raw/orders.csv", parse_dates=["order_date"])
delivery = pd.read_csv("data/processed/delivery.csv", parse_dates=["delivery_date"])
billing = pd.read_csv("data/processed/billing.csv")
payments = pd.read_csv("data/processed/payments.csv", parse_dates=["payment_date"])

# Merge → Fact Table
df = orders.merge(delivery[["order_id", "delivery_date"]], on="order_id")
df = df.merge(billing[["order_id", "invoice_amount"]], on="order_id")
df = df.merge(payments[["order_id", "payment_date"]], on="order_id")

df.to_csv("data/processed/fact_orders.csv", index=False)

print("✅ Fact table created")