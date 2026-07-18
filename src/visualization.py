import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

# Convert columns
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

# Remove invalid rows
df = df.dropna(subset=["Order Date", "Sales", "Profit"])

# -----------------------------
# Monthly Sales Trend
# -----------------------------
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_sales.png")
plt.close()

# -----------------------------
# Category Wise Sales
# -----------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(7, 5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("charts/category_sales.png")
plt.close()

# -----------------------------
# Profit Distribution
# -----------------------------
profit = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category:")
print(profit)

print("\nUnique Categories:")
print(df["Category"].unique())

print("\nTotal Profit:", df["Profit"].sum())

# Create pie chart only if profit values exist
profit = profit[profit > 0]

if not profit.empty:
    plt.figure(figsize=(6, 6))
    plt.pie(
        profit.values,
        labels=profit.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Profit Distribution")
    plt.tight_layout()
    plt.savefig("charts/profit_distribution.png")
    plt.close()
else:
    print("⚠️ Profit chart skipped because all values are zero.")

# -----------------------------
# Top 10 Products
# -----------------------------
top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10, 6))
plt.barh(top_products.index, top_products.values)
plt.title("Top 10 Products")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.close()

print("\n✅ All charts generated successfully!")