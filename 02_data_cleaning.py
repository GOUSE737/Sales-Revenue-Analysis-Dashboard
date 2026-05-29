"""
Sales & Revenue Analysis Dashboard
Step 2: Data Cleaning
"""
import pandas as pd
import numpy as np
from datetime import datetime

df = pd.read_csv("/home/claude/sales_dashboard/data/raw_sales_data.csv")
print(f"Raw shape: {df.shape}")
print(f"Duplicates: {df.duplicated().sum()}")
print(f"Nulls:\n{df.isnull().sum()}")

# 1. Remove duplicates
df.drop_duplicates(inplace=True)
print(f"\nAfter dedup: {df.shape}")

# 2. Standardise text columns
df["Gender"] = df["Gender"].str.strip().str.title()
df["Region"] = df["Region"].str.strip().str.title()
df["Payment_Method"] = df["Payment_Method"].str.strip().str.title()
df["Delivery_Status"] = df["Delivery_Status"].str.strip().str.title()
df["Product_Category"] = df["Product_Category"].str.strip().str.title()
df["State"] = df["State"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()

# 3. Fix date formats  (handles both YYYY-MM-DD and DD/MM/YYYY)
def parse_date(d):
    if pd.isna(d):
        return pd.NaT
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(str(d), fmt)
        except ValueError:
            pass
    return pd.NaT

df["Order_Date"] = df["Order_Date"].apply(parse_date)
df = df.dropna(subset=["Order_Date"])
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 4. Derived date columns
df["Order_Year"]  = df["Order_Date"].dt.year
df["Order_Month"] = df["Order_Date"].dt.month
df["Order_Month_Name"] = df["Order_Date"].dt.strftime("%b")
df["Order_Quarter"] = df["Order_Date"].dt.quarter

# 5. Handle outlier Unit_Price (negatives + absurd values)
q1, q3 = df["Unit_Price"].quantile([0.01, 0.99])
df = df[(df["Unit_Price"] >= 1) & (df["Unit_Price"] <= q3 * 3)]

# 6. Recalculate Revenue / Cost / Profit to ensure consistency
df["Revenue"] = (df["Unit_Price"] * df["Quantity"] * (1 - df["Discount"])).round(2)
df["Profit"]  = (df["Revenue"] - df["Cost"]).round(2)
df["Profit_Margin"] = (df["Profit"] / df["Revenue"] * 100).round(2)

# 7. Fill remaining nulls
df["Age"] = df["Age"].fillna(df["Age"].median()).astype(int)
df["Discount"] = df["Discount"].fillna(0.0)
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown Customer")
df["City"] = df["City"].fillna("Unknown City")
df["Payment_Method"] = df["Payment_Method"].fillna("Unknown")
df["Delivery_Status"] = df["Delivery_Status"].fillna("Unknown")

# 8. Validate categorical values
valid_gender   = {"Male","Female"}
valid_delivery = {"Delivered","Pending","Cancelled","Returned","Unknown"}
df = df[df["Gender"].isin(valid_gender)]
df = df[df["Delivery_Status"].isin(valid_delivery)]

# 9. Reset index
df.reset_index(drop=True, inplace=True)

# 10. Save cleaned dataset
df.to_csv("/home/claude/sales_dashboard/data/cleaned_sales_data.csv", index=False)
print(f"\n✅  Cleaned dataset saved: {df.shape}")
print(f"Date range: {df['Order_Date'].min().date()} → {df['Order_Date'].max().date()}")
print(f"Total Revenue: ₹{df['Revenue'].sum():,.0f}")
print(f"Total Profit:  ₹{df['Profit'].sum():,.0f}")
print(f"Null counts after cleaning:\n{df.isnull().sum()}")
