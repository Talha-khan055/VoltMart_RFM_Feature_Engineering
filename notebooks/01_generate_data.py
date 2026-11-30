
import pandas as pd
import numpy as np

# Fixed settings to make the generated data reproducible
np.random.seed(42)

START_DATE = "2025-12-01"
END_DATE = "2026-11-30"

# Fixed reference date for all Recency calculations
REFERENCE_DATE = pd.Timestamp("2026-11-30")

# Generate 500 customers
customer_ids = [f"CUST{i:04d}" for i in range(1, 501)]

transactions = []
transaction_id = 1

for customer_id in customer_ids:

    # Include one-time buyers and customers who purchase repeatedly
    customer_type = np.random.choice(
        ["one_time", "occasional", "regular", "frequent"],
        p=[0.15, 0.40, 0.30, 0.15]
    )

    if customer_type == "one_time":
        purchase_count = 1
    elif customer_type == "occasional":
        purchase_count = np.random.randint(2, 6)
    elif customer_type == "regular":
        purchase_count = np.random.randint(6, 13)
    else:
        purchase_count = np.random.randint(13, 26)

    # Generate different purchase dates across the full date range
    purchase_dates = np.random.choice(
        pd.date_range(START_DATE, END_DATE),
        size=purchase_count,
        replace=True
    )

    for purchase_date in purchase_dates:
        amount = round(np.random.uniform(20, 2000), 2)

        transactions.append({
            "TransactionID": f"TXN{transaction_id:06d}",
            "CustomerID": customer_id,
            "PurchaseDate": purchase_date,
            "Amount": amount
        })

        transaction_id += 1

# Create the transaction DataFrame
df = pd.DataFrame(transactions)

# Sort transactions by date
df["PurchaseDate"] = pd.to_datetime(df["PurchaseDate"])
df = df.sort_values("PurchaseDate")

# Save the generated dataset
df.to_csv("data/voltmart_transactions.csv", index=False)

print("Synthetic VoltMart dataset generated successfully!")
print("Reference date for Recency:", REFERENCE_DATE.date())
print("Total transactions:", len(df))
print("Total customers:", df["CustomerID"].nunique())
print("One-time buyers:", (df.groupby("CustomerID").size() == 1).sum())
print("Date range:", df["PurchaseDate"].min().date(), "to", df["PurchaseDate"].max().date())
print("\nFirst five rows:")
print(df.head())
