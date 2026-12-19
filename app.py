import streamlit as st
import pandas as pd
from pathlib import Path
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="E-Commerce 360° Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional Light Theme
st.markdown("""
<style>
    :root {
        color-scheme: light;
    }

    html, body, [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"], .stApp, .main {
        background-color: #F5F7FB !important;
        color: #172554 !important;
    }

    [data-testid="stHeader"] {
        background-color: #F5F7FB !important;
    }

    [data-testid="stMainBlockContainer"] {
        background-color: #F5F7FB !important;
        padding-top: 2rem;
    }

    h1, h2, h3, h4, p {
        color: #172554;
    }

    h1 {
        font-weight: 800;
    }

    h2, h3 {
        color: #1E3A5F;
        font-weight: 700;
    }

    /* KPI Cards */
    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #CBD5E1;
        box-shadow: 0 2px 5px rgba(0,0,0,0.04);
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {
        color: #475569 !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] div {
        color: #172554 !important;
        font-weight: 800 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"],
    [data-testid="stSidebar"] > div:first-child {
        background-color: #DCE6F1 !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span {
        color: #172554 !important;
    }

    [data-testid="stSidebar"] label {
        font-weight: 700 !important;
    }

    /* Sidebar Inputs */
    [data-testid="stSidebar"] [data-baseweb="select"] > div,
    [data-testid="stSidebar"] input {
        background-color: #FFFFFF !important;
        color: #172554 !important;
        border: 1px solid #94A3B8 !important;
        -webkit-text-fill-color: #172554 !important;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] {
        background-color: #DBEAFE !important;
        border: 1px solid #93C5FD !important;
    }

    [data-testid="stSidebar"] [data-baseweb="tag"] span {
        color: #1E3A8A !important;
    }

    [data-testid="stSidebar"] [data-testid="stDateInput"] input {
        background-color: #FFFFFF !important;
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
        opacity: 1 !important;
    }

    /* Charts */
    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 8px;
    }

    /* Dataframe */
    [data-testid="stDataFrame"] {
        background-color: #FFFFFF !important;
    }

    /* Download Button */
    [data-testid="stDownloadButton"] button {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Project Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "master_sales_dataset.csv"

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# Sidebar Filters
st.sidebar.title("🔎 Dashboard Filters")

states = sorted(df["seller_state"].dropna().unique())

selected_states = st.sidebar.multiselect(
    "Select Seller State",
    options=states,
    default=states
)

# Date Filter
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

min_date = df["order_purchase_timestamp"].min().date()
max_date = df["order_purchase_timestamp"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Purchase Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply Date Filter
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = end_date = selected_dates

purchase_dates = df["order_purchase_timestamp"].dt.date

df = df[
    (purchase_dates >= start_date) &
    (purchase_dates <= end_date)
]

# Apply State Filter
df = df[df["seller_state"].isin(selected_states)]

if df.empty:
    st.warning(
        "No records match the selected filters. "
        "Please select at least one seller state "
        "or widen the purchase date range."
    )
    st.stop()

# Dashboard Header
st.markdown("""
<div style="
    background: linear-gradient(120deg, #172554, #2563EB);
    padding: 28px;
    border-radius: 15px;
    margin-bottom: 20px;
">
    <h1 style="color: white; margin: 0;">
        🛒 E-Commerce 360° Analytics
    </h1>
    <p style="color: #DBEAFE; font-size: 17px;">
        Interactive Business Intelligence Dashboard
    </p>
    <p style="color: #BFDBFE; font-size: 13px;">
        Brazilian E-Commerce Dataset |
        Business Performance & Customer Insights
    </p>
</div>
""", unsafe_allow_html=True)

st.success("Dataset connected successfully!")

# EXECUTIVE OVERVIEW
st.divider()
st.header("📊 Executive Overview")

total_sales = df["price"].sum()
total_orders = df["order_id"].nunique()
total_customers = df["customer_unique_id"].nunique()
total_items = len(df)
avg_price = df["price"].mean()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Gross Item Sales", f"R$ {total_sales/1000000:.2f}M")
col2.metric("Orders", f"{total_orders:,}")
col3.metric("Customers", f"{total_customers:,}")
col4.metric("Items Sold", f"{total_items/1000:.2f}K")
col5.metric("Avg Item Price", f"R$ {avg_price:.2f}")

# DATASET INFORMATION
st.divider()
st.subheader("Dataset Information")

info1, info2, info3 = st.columns(3)

info1.metric("Total Records", f"{len(df):,}")
info2.metric("Total Columns", len(df.columns))
info3.metric("Unique Orders", f"{df['order_id'].nunique():,}")

# DATASET PREVIEW
st.divider()
st.subheader("Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

# SALES ANALYSIS
st.divider()
st.header("📈 Sales Analysis")

monthly_sales = (
    df.groupby(
        df["order_purchase_timestamp"].dt.to_period("M")
    )["price"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = (
    monthly_sales["order_purchase_timestamp"].astype(str)
)

st.subheader("Monthly Gross Sales Trend")

fig = px.line(
    monthly_sales,
    x="Month",
    y="price",
    title="Monthly Gross Sales Trend",
    markers=True,
    labels={
        "Month": "Month",
        "price": "Gross Sales (BRL)"
    }
)

fig.update_layout(
    template="plotly_white",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# CATEGORY-WISE SALES
st.subheader("Sales by Product Category")

category_sales = (
    df.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

category_df = category_sales.reset_index()
category_df.columns = ["Category", "Sales"]

fig = px.bar(
    category_df,
    x="Sales",
    y="Category",
    orientation="h",
    title="Top 10 Product Categories by Gross Sales",
    labels={
        "Sales": "Gross Sales (BRL)",
        "Category": "Product Category"
    },
    text_auto=".2s"
)

fig.update_layout(
    template="plotly_white",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# CUSTOMER INSIGHTS
st.divider()
st.header("👥 Customer Insights")

customer_count = (
    df.groupby("customer_unique_id")["order_id"]
    .nunique()
)

repeat_customers = (customer_count > 1).sum()
one_time_customers = (customer_count == 1).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", f"{len(customer_count):,}")
col2.metric("Repeat Customers", f"{repeat_customers:,}")
col3.metric("One-Time Customers", f"{one_time_customers:,}")

st.subheader("Customer Purchase Behaviour")

customer_type = pd.Series({
    "One-Time Customers": one_time_customers,
    "Repeat Customers": repeat_customers
})

customer_df = customer_type.reset_index()
customer_df.columns = ["Customer Type", "Customers"]

fig = px.pie(
    customer_df,
    names="Customer Type",
    values="Customers",
    title="Customer Purchase Behaviour",
    hole=0.45
)

fig.update_traces(
    textinfo="percent+label",
    hovertemplate="%{label}: %{value:,} customers (%{percent})"
)

fig.update_layout(template="plotly_white")

st.plotly_chart(fig, use_container_width=True)

# SELLER PERFORMANCE
st.divider()
st.header("🏪 Seller Performance")

seller_sales = (
    df.groupby("seller_id")["price"]
    .sum()
    .sort_values(ascending=False)
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Sellers", f"{df['seller_id'].nunique():,}")
col2.metric("Total Seller Sales", f"R$ {df['price'].sum()/1000000:.2f}M")
col3.metric("Average Seller Sales", f"R$ {seller_sales.mean():,.2f}")

st.subheader("Top 10 Sellers by Gross Sales")

top_sellers = seller_sales.head(10).reset_index()
top_sellers.columns = ["Seller ID", "Sales"]

fig = px.bar(
    top_sellers,
    x="Sales",
    y="Seller ID",
    orientation="h",
    title="Top 10 Sellers by Gross Sales",
    labels={
        "Sales": "Gross Sales (BRL)",
        "Seller ID": "Seller"
    },
    text_auto=".2s"
)

fig.update_layout(
    template="plotly_white",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# STATE-WISE SELLER SALES
st.subheader("Sales by Seller State")

state_sales = (
    df.groupby("seller_state")["price"]
    .sum()
    .sort_values(ascending=False)
)

state_df = state_sales.reset_index()
state_df.columns = ["Seller State", "Sales"]

fig = px.bar(
    state_df,
    x="Seller State",
    y="Sales",
    title="Gross Sales by Seller State",
    labels={
        "Seller State": "State",
        "Sales": "Gross Sales (BRL)"
    },
    text_auto=".2s"
)

fig.update_layout(template="plotly_white")

st.plotly_chart(fig, use_container_width=True)

# PAYMENTS & DELIVERY
st.divider()
st.header("💳 Payments & Delivery Analysis")

st.subheader("Payment Method Analysis")

payment_file = BASE_DIR / "data" / "processed" / "payments_clean.csv"

if payment_file.exists():

    payments = pd.read_csv(payment_file)

    payment_summary = (
        payments.groupby("payment_type")["payment_value"]
        .sum()
        .sort_values(ascending=False)
    )

    payment_df = payment_summary.reset_index()
    payment_df.columns = ["Payment Method", "Payment Value"]

    fig = px.pie(
        payment_df,
        names="Payment Method",
        values="Payment Value",
        title="Payment Distribution by Value",
        hole=0.45
    )

    fig.update_traces(
        textinfo="percent+label",
        hovertemplate="%{label}: R$ %{value:,.2f} (%{percent})"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("Payment dataset not found.")

# DELIVERY PERFORMANCE
st.subheader("Delivery Performance")

delivered = df.dropna(
    subset=[
        "order_purchase_timestamp",
        "order_delivered_customer_date"
    ]
).copy()

delivered["delivery_days"] = (
    pd.to_datetime(delivered["order_delivered_customer_date"])
    - delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

avg_delivery = (
    delivered.groupby("order_id")["delivery_days"]
    .first()
    .mean()
)

col1, col2 = st.columns(2)

col1.metric("Average Delivery Days", f"{avg_delivery:.2f} Days")
col2.metric(
    "Delivered Orders",
    f"{delivered['order_id'].nunique():,}"
)

st.subheader("Delivery Time Distribution")

delivery_chart = (
    delivered.groupby("order_id")["delivery_days"]
    .first()
)

delivery_distribution = (
    delivery_chart.value_counts()
    .sort_index()
    .head(30)
    .reset_index()
)

delivery_distribution.columns = ["Delivery Days", "Orders"]

fig = px.bar(
    delivery_distribution,
    x="Delivery Days",
    y="Orders",
    title="Delivery Time Distribution",
    labels={
        "Delivery Days": "Delivery Time (Days)",
        "Orders": "Number of Orders"
    },
    text_auto=True
)

fig.update_layout(
    template="plotly_white",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# DOWNLOAD FILTERED DATA
st.divider()
st.subheader("📥 Download Filtered Data")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="ecommerce_filtered_data.csv",
    mime="text/csv"
)

# FOOTER
st.divider()

st.markdown("""
<div style="
    text-align: center;
    padding: 20px;
    color: #64748B;
">
    <h4 style="color: #172554;">
        E-Commerce 360° Analytics
    </h4>
    <p>Built with Python | SQL | Power BI | Streamlit | Plotly</p>
    <p>Data Analytics Portfolio Project | 2026</p>
</div>
""", unsafe_allow_html=True) 