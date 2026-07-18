import pandas as pd
import pandas as pd

df = pd.read_csv("dataset/sales_data.csv")

print(df.shape)
print(df.columns)
print(df.head())


# Load original dataset
df = pd.read_csv("dataset/sales_data.csv")

print("=" * 60)
print("SALES DATA ANALYSIS DASHBOARD")
print("=" * 60)

print("\nDataset Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

# Convert numeric columns
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

# Remove rows with missing Sales/Profit
df = df.dropna(subset=["Sales", "Profit"])

print("\nDataset Shape After Cleaning:", df.shape)

# -----------------------------
# Basic KPIs
# -----------------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
average_order = df["Sales"].mean()

print("\n========== KPI ==========")
print(f"Total Sales          : ${total_sales:,.2f}")
print(f"Total Profit         : ${total_profit:,.2f}")
print(f"Total Orders         : {total_orders}")
print(f"Average Order Value  : ${average_order:.2f}")

# -----------------------------
# Top Products
# -----------------------------
print("\n========== TOP 10 PRODUCTS ==========")

top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_products)

# -----------------------------
# Category Wise Sales
# -----------------------------
print("\n========== CATEGORY WISE SALES ==========")

category_sales = (
    df.groupby("Category")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print(category_sales)

# -----------------------------
# Region Wise Sales
# -----------------------------
print("\n========== REGION WISE SALES ==========")

region_sales = (
    df.groupby("Region")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print(region_sales)

# -----------------------------
# Top Customers
# -----------------------------
print("\n========== TOP 10 CUSTOMERS ==========")

top_customers = (
    df.groupby("Customer Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_customers)

print("\n✅ Analysis Completed Successfully!")