
# VoltMart RFM Feature Engineering

## Project Overview
This project generates synthetic VoltMart transaction data and calculates Recency, Frequency, and Monetary (RFM) features for customer segmentation.

## Dataset
- 500 customers
- 3,586 transactions
- Date range: 2025-12-01 to 2026-11-30
- 72 one-time buyers
- No missing values

## Fixed Reference Date
30 November 2026

The fixed reference date ensures Recency calculations remain consistent when the scripts are rerun.

## RFM Features
- Recency: Days since the customer's last purchase.
- Frequency: Total number of transactions.
- Monetary: Total amount spent by the customer.

Each metric receives a score from 1 to 5 using percentile-based ranking. Higher Recency scores represent more recent purchases.

## Project Files
- `notebooks/01_generate_data.py` – Generates synthetic transaction data.
- `notebooks/02_rfm_features.py` – Calculates RFM metrics and scores.
- `data/voltmart_transactions.csv` – Generated transaction dataset.
- `data/rfm_features.csv` – Final customer-level RFM dataset.

## Technologies
- Python
- Pandas
- NumPy

## How to Run
```bash
python notebooks/01_generate_data.py
python notebooks/02_rfm_features.py
```
