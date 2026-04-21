import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs/charts", exist_ok=True)

df = pd.read_csv("data/processed/fact_orders.csv", parse_dates=["order_date", "delivery_date", "payment_date"])

# Delivery Delay
df["delivery_delay"] = (df["delivery_date"] - df["order_date"]).dt.days

# Payment Delay
df["payment_delay"] = (df["payment_date"] - df["delivery_date"]).dt.days

# Revenue Trend
revenue = df.groupby("order_date")["invoice_amount"].sum()

# Plot
plt.figure()
revenue.plot(title="Revenue Over Time")
plt.savefig("outputs/charts/revenue.png")

print("✅ Analytics complete + chart generated")