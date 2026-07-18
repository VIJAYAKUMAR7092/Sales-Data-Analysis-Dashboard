import streamlit as st
import pandas as pd

# Page Config
st.set_page_config(
    page_title="Sales Data Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Data Analysis Dashboard")

# Load Data
df = pd.read_csv("dataset/sales_data.csv")

# Convert columns
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

# KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")
col3.metric("🛒 Total Orders", total_orders)

st.divider()

# Category Wise Sales
st.subheader("Category Wise Sales")

category_sales = df.groupby("Category")["Sales"].sum()

st.bar_chart(category_sales)

# Region Wise Sales
st.subheader("Region Wise Sales")

region_sales = df.groupby("Region")["Sales"].sum()

st.bar_chart(region_sales)

# Monthly Sales
st.subheader("Monthly Sales Trend")

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

st.line_chart(monthly_sales)

# Top Products
st.subheader("Top 10 Products")

top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

st.dataframe(top_products)