import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# Page configuration
# ---------------------------

st.set_page_config(
    page_title="Indian E-commerce Analytics",
    layout="wide"
)

st.title("Indian E-commerce Business Analytics Dashboard")

# ---------------------------
# Load datasets
# ---------------------------

orders = pd.read_csv("data/List of Orders.csv")
details = pd.read_csv("data/Order Details.csv")
target = pd.read_csv("data/Sales target.csv")

# ---------------------------
# Merge orders and details
# ---------------------------

df = pd.merge(orders, details, on="Order ID")

# ---------------------------
# Date processing
# ---------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# Convert month to STRING to avoid Plotly Period errors
df["Month"] = df["Order Date"].dt.strftime("%Y-%m")

# Process target month column
target["Month"] = pd.to_datetime(
    target["Month of Order Date"],
    format="%b-%y"
).dt.strftime("%Y-%m")

# ---------------------------
# KPI Metrics
# ---------------------------

total_sales = df["Amount"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{int(total_sales):,}")
col2.metric("Total Profit", f"₹{int(total_profit):,}")
col3.metric("Total Orders", total_orders)

st.divider()

# ---------------------------
# Monthly Sales Trend
# ---------------------------

monthly_sales = df.groupby("Month")["Amount"].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Amount",
    title="Monthly Sales Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------------------
# Sales by State
# ---------------------------

state_sales = df.groupby("State")["Amount"].sum().reset_index()

fig2 = px.bar(
    state_sales,
    x="State",
    y="Amount",
    title="Sales by State"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------------------
# Profit by Category
# ---------------------------

category_profit = df.groupby("Category")["Profit"].sum().reset_index()

fig3 = px.bar(
    category_profit,
    x="Category",
    y="Profit",
    title="Profit by Category"
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------------------
# Top Cities by Sales
# ---------------------------

city_sales = df.groupby("City")["Amount"].sum().reset_index()

city_sales = city_sales.sort_values("Amount", ascending=False).head(10)

fig4 = px.bar(
    city_sales,
    x="City",
    y="Amount",
    title="Top Cities by Sales"
)

st.plotly_chart(fig4, use_container_width=True)

# ---------------------------
# Sales vs Target
# ---------------------------

actual_sales = df.groupby("Month")["Amount"].sum().reset_index()

sales_vs_target = pd.merge(
    actual_sales,
    target,
    on="Month",
    how="left"
)

fig5 = px.line(
    sales_vs_target,
    x="Month",
    y=["Amount", "Target"],
    title="Sales vs Target"
)

st.plotly_chart(fig5, use_container_width=True)