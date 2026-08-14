import pandas as pd
import numpy as np

# ==========================================
# DAY 14 - POWER BI MODEL PYTHON CROSS-CHECK
# ==========================================

# File paths
CUSTOMERS_FILE = "Capstone Customers.csv"
ORDERS_FILE = "Capstone Orders.csv"

# ------------------------------------------
# 1. Load data
# ------------------------------------------

customers = pd.read_csv(CUSTOMERS_FILE)
orders = pd.read_csv(ORDERS_FILE)

print("========== DATA LOADED ==========")
print("Customers:", customers.shape)
print("Orders:", orders.shape)

# ------------------------------------------
# 2. Clean Customers
# ------------------------------------------

# Trim text columns
for col in ["CustomerName", "Region", "Segment"]:
    customers[col] = customers[col].astype(str).str.strip()

# Standardise casing
customers["Region"] = customers["Region"].str.title()
customers["Segment"] = customers["Segment"].str.title()

# Remove duplicate rows
customers = customers.drop_duplicates()

# Convert date
customers["JoinDate"] = pd.to_datetime(
    customers["JoinDate"],
    errors="coerce"
)

# ------------------------------------------
# 3. Clean Orders
# ------------------------------------------

# Trim text columns
for col in ["Category"]:
    orders[col] = orders[col].astype(str).str.strip()

# Standardise casing
orders["Category"] = orders["Category"].str.title()

# Remove duplicate rows
orders = orders.drop_duplicates()

# Convert data types
orders["OrderDate"] = pd.to_datetime(
    orders["OrderDate"],
    errors="coerce"
)

orders["Sales"] = pd.to_numeric(
    orders["Sales"],
    errors="coerce"
)

orders["Profit"] = pd.to_numeric(
    orders["Profit"],
    errors="coerce"
)

orders["Quantity"] = pd.to_numeric(
    orders["Quantity"],
    errors="coerce"
)

orders["Discount"] = pd.to_numeric(
    orders["Discount"],
    errors="coerce"
)

# ------------------------------------------
# 4. Verify required values
# ------------------------------------------

print("\n========== POWER QUERY CHECK ==========")

print("Unique Regions:")
print(sorted(customers["Region"].dropna().unique()))

print(
    "Number of Regions:",
    customers["Region"].nunique()
)

print("\nUnique Categories:")
print(sorted(orders["Category"].dropna().unique()))

print(
    "Number of Categories:",
    orders["Category"].nunique()
)

# ------------------------------------------
# 5. Check duplicates and missing values
# ------------------------------------------

print("\n========== DATA QUALITY ==========")

print("Customer duplicate rows:",
      customers.duplicated().sum())

print("Order duplicate rows:",
      orders.duplicated().sum())

print("\nMissing values in Customers:")
print(customers.isnull().sum())

print("\nMissing values in Orders:")
print(orders.isnull().sum())

# ------------------------------------------
# 6. Merge Customers + Orders
# ------------------------------------------

merged = pd.merge(
    customers,
    orders,
    on="CustomerID",
    how="inner"
)

print("\n========== DATA MODEL ==========")
print("Merged rows:", len(merged))

# ------------------------------------------
# 7. DAX Measure Equivalent
# ------------------------------------------

total_sales = orders["Sales"].sum()

total_profit = orders["Profit"].sum()

order_count = orders["OrderID"].nunique()

average_order_value = (
    total_sales / order_count
)

profit_margin = (
    total_profit / total_sales
)

print("\n========== 5 MEASURES ==========")

print(f"Total Sales: {total_sales:,.2f}")

print(f"Total Profit: {total_profit:,.2f}")

print(f"Order Count: {order_count}")

print(
    f"Average Order Value: "
    f"{average_order_value:,.2f}"
)

print(
    f"Profit Margin %: "
    f"{profit_margin * 100:.2f}%"
)

# ------------------------------------------
# 8. % of Total Sales
# ------------------------------------------

orders["% of Total Sales"] = (
    orders["Sales"] / total_sales
)

print(
    f"\n% of Total Sales check: "
    f"{orders['% of Total Sales'].sum() * 100:.2f}%"
)

# ------------------------------------------
# 9. Region Analysis
# ------------------------------------------

region_analysis = (
    merged.groupby("Region")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
)

region_analysis["Profit_Margin_%"] = (
    region_analysis["Total_Profit"]
    / region_analysis["Total_Sales"]
    * 100
)

print("\n========== REGION ANALYSIS ==========")

print(
    region_analysis.to_string(
        index=False,
        formatters={
            "Total_Sales": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format,
            "Profit_Margin_%": "{:.2f}%".format
        }
    )
)

# ------------------------------------------
# 10. Segment Analysis
# ------------------------------------------

segment_analysis = (
    merged.groupby("Segment")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
)

print("\n========== SEGMENT ANALYSIS ==========")
print(segment_analysis.to_string(index=False))

# ------------------------------------------
# 11. South Region Cross-check
# ------------------------------------------

south_sales = merged.loc[
    merged["Region"] == "South",
    "Sales"
].sum()

south_profit = merged.loc[
    merged["Region"] == "South",
    "Profit"
].sum()

print("\n========== SOUTH REGION CROSS-CHECK ==========")

print(f"South Total Sales: {south_sales:,.2f}")
print(f"South Total Profit: {south_profit:,.2f}")

# ------------------------------------------
# 12. Final verification
# ------------------------------------------

print("\n========== FINAL VERIFICATION ==========")

if customers["Region"].nunique() == 5:
    print("PASS: Region has exactly 5 values")
else:
    print("CHECK: Region count is not 5")

if orders["Category"].nunique() == 6:
    print("PASS: Category has exactly 6 values")
else:
    print("CHECK: Category count is not 6")

if abs(
    orders["Sales"].sum() - total_sales
) < 0.01:
    print("PASS: Total Sales calculation verified")

print("\nDay 14 Python cross-check completed successfully.")
