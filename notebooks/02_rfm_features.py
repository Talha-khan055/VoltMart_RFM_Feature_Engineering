
import pandas as pd

# Fixed reference date: do not change this when rerunning the project
REFERENCE_DATE = pd.Timestamp("2026-11-30")

# Load synthetic transaction data
df = pd.read_csv("data/voltmart_transactions.csv")

# Convert purchase dates to datetime
df["PurchaseDate"] = pd.to_datetime(df["PurchaseDate"])

# Calculate Recency, Frequency, and Monetary for each customer
rfm = df.groupby("CustomerID").agg(
    Recency=("PurchaseDate", lambda x: (REFERENCE_DATE - x.max()).days),
    Frequency=("TransactionID", "count"),
    Monetary=("Amount", "sum")
).reset_index()

# Assign scores from 1 to 5 using percentile rankings
# Lower Recency is better, so its score is reversed
rfm["R_score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Save RFM features
rfm.to_csv("data/rfm_features.csv", index=False)

print("RFM features calculated successfully!")
print("Reference date:", REFERENCE_DATE.date())
print("Total customers:", len(rfm))
print("\nRFM preview:")
print(rfm.head())
print("\nScore ranges:")
print(rfm[["R_score", "F_score", "M_score"]].agg(["min", "max"]))

