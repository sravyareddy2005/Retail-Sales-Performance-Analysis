
import streamlit as st
import pandas as pd
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Retail Sales Performance Analysis")
st.write("Interactive analysis of retail sales and customer behaviour.")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("retail_sales_dataset.csv")

try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset file not found. Upload retail_sales_dataset.csv to GitHub.")
    st.stop()

# Data cleaning
df.columns = df.columns.str.strip()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

numeric_columns = [
    "Age", "Quantity", "Price per Unit", "Total Amount"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["Date", "Quantity", "Total Amount"])

# Sidebar filters
st.sidebar.header("Filters")

categories = ["All"] + sorted(df["Product Category"].dropna().unique().tolist())

selected_category = st.sidebar.selectbox(
    "Product Category",
    categories
)

genders = ["All"] + sorted(df["Gender"].dropna().unique().tolist())

selected_gender = st.sidebar.selectbox(
    "Gender",
    genders
)

# Apply filters
filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Product Category"] == selected_category
    ]

if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["Gender"] == selected_gender
    ]

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# Extract data
sales = filtered_df["Total Amount"]
quantity = filtered_df["Quantity"]

# Sales calculations using NumPy
total_sales = np.sum(sales)
average_sales = np.mean(sales)
median_sales = np.median(sales)
highest_sales = np.max(sales)
lowest_sales = np.min(sales)

std_dev = np.std(sales)
variance = np.var(sales)

total_quantity = np.sum(quantity)
average_quantity = np.mean(quantity)
max_quantity = np.max(quantity)

# Sales overview
st.header("💰 Sales Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Average Sales", f"₹{average_sales:,.2f}")
col3.metric("Median Sales", f"₹{median_sales:,.2f}")

col4, col5, col6 = st.columns(3)

col4.metric("Highest Sale", f"₹{highest_sales:,.0f}")
col5.metric("Lowest Sale", f"₹{lowest_sales:,.0f}")
col6.metric("Total Transactions", f"{len(filtered_df):,}")

st.divider()

# Quantity analysis
st.header("📦 Quantity Analysis")

q1, q2, q3 = st.columns(3)

q1.metric("Total Quantity Sold", f"{total_quantity:,.0f}")
q2.metric("Average Quantity", f"{average_quantity:.2f}")
q3.metric("Maximum Quantity", f"{max_quantity:,.0f}")

st.divider()

# Statistical analysis
st.header("📈 Statistical Analysis")

s1, s2 = st.columns(2)

s1.metric("Standard Deviation", f"{std_dev:,.2f}")
s2.metric("Variance", f"{variance:,.2f}")

st.divider()

# Category-wise sales
st.header("🛍️ Category-wise Sales")

category_sales = (
    filtered_df.groupby("Product Category")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)

# Gender-wise sales
st.header("👥 Gender-wise Sales")

gender_sales = (
    filtered_df.groupby("Gender")["Total Amount"]
    .sum()
)

st.bar_chart(gender_sales)

# Monthly sales
st.header("📅 Monthly Sales")

monthly_data = filtered_df.copy()
monthly_data["Month"] = monthly_data["Date"].dt.to_period("M").astype(str)

monthly_sales = (
    monthly_data.groupby("Month")["Total Amount"]
    .sum()
    .sort_index()
)

st.line_chart(monthly_sales)

# Dataset preview
st.header("📋 Dataset Preview")

st.dataframe(filtered_df, use_container_width=True)

# Dataset information
st.header("Dataset Information")

st.write("Total Records:", len(filtered_df))
st.write("Total Columns:", len(filtered_df.columns))

st.success("Retail Sales Analysis Completed Successfully!")
