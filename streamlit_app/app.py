import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="E-Commerce 360° Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. PROFESSIONAL LIGHT THEME
# =========================================================

st.markdown("""
<style>

/* Main Application */

:root {
    color-scheme: light;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background-color: #F3F6FC !important;
    color: #172554 !important;
}

[data-testid="stHeader"] {
    background-color: #F3F6FC !important;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 100%;
}

/* Text */

html, body, [class*="css"] {
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

h1, h2, h3, h4, p, label {
    color: #172554;
}

h1 {
    font-weight: 800 !important;
}

h2, h3 {
    font-weight: 700 !important;
    color: #1E3A8A !important;
}

p {
    color: #475569;
}

/* Dashboard Header */

.dashboard-header {
    background: linear-gradient(
        120deg,
        #172554 0%,
        #1D4ED8 65%,
        #3B82F6 100%
    );

    padding: 35px;
    border-radius: 16px;
    margin-bottom: 22px;
    box-shadow: 0 5px 18px rgba(30, 64, 175, 0.15);
}

.dashboard-header h1 {
    color: #FFFFFF !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.dashboard-header .subtitle {
    color: #DBEAFE !important;
    font-size: 17px;
}

.dashboard-header .description {
    color: #BFDBFE !important;
    font-size: 13px;
    margin-bottom: 0;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #E2EAF5 !important;
    border-right: 1px solid #CBD5E1;
}

[data-testid="stSidebar"] > div:first-child {
    background-color: #E2EAF5 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #172554 !important;
}

[data-testid="stSidebar"] h1 {
    font-size: 22px !important;
    font-weight: 800 !important;
}

[data-testid="stSidebar"] label {
    font-weight: 600 !important;
}

/* Sidebar Input Fields */

[data-testid="stSidebar"] input,
[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
    color: #172554 !important;
    border-color: #94A3B8 !important;
}

[data-testid="stSidebar"] input {
    -webkit-text-fill-color: #172554 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #DBEAFE !important;
    border: 1px solid #93C5FD !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #1E40AF !important;
}

/* Dropdown Menus */

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="select"] ul {
    background-color: #FFFFFF !important;
}

[data-baseweb="menu"] li {
    color: #172554 !important;
}

/* KPI Cards */

[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 20px !important;
    border-radius: 13px !important;
    border: 1px solid #D5DFED !important;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
    transition: 0.2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #60A5FA !important;
    box-shadow: 0 5px 15px rgba(37, 99, 235, 0.10);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #64748B !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #172554 !important;
    font-size: 26px !important;
    font-weight: 800 !important;
}

/* Success and Warning Messages */

[data-testid="stAlert"] {
    border-radius: 10px;
}

[data-testid="stAlert"] p {
    color: inherit !important;
}

/* Section Spacing */

[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    margin-top: 12px;
    margin-bottom: 18px;
}

hr {
    border-color: #CBD5E1 !important;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* Charts */

[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0;
    border-radius: 13px;
    padding: 10px;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.03);
}

/* Dataframe */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

/* Buttons */

.stDownloadButton button,
.stButton button {
    background: #1D4ED8 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 10px 22px !important;
    font-weight: 600 !important;
    transition: 0.2s ease;
}

.stDownloadButton button:hover,
.stButton button:hover {
    background: #1E40AF !important;
    color: #FFFFFF !important;
}

/* Responsive */

@media (max-width: 768px) {

    [data-testid="stMainBlockContainer"] {
        padding: 1rem;
    }

    .dashboard-header {
        padding: 22px;
    }

    .dashboard-header h1 {
        font-size: 25px;
    }

    [data-testid="stMetric"] {
        padding: 12px !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] div {
        font-size: 20px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "master_sales_dataset.csv"
)

PAYMENT_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "payments_clean.csv"
)


# =========================================================
# 4. LOAD DATASET
# =========================================================

@st.cache_data
def load_data(path):

    data = pd.read_csv(path)

    data["order_purchase_timestamp"] = pd.to_datetime(
        data["order_purchase_timestamp"],
        errors="coerce"
    )

    return data


@st.cache_data
def load_payments(path):

    if not Path(path).exists():
        return None

    return pd.read_csv(path)


try:

    if not DATA_PATH.exists():

        st.error(
            f"Dataset not found: {DATA_PATH}"
        )

        st.stop()

    original_df = load_data(str(DATA_PATH))

except Exception as e:

    st.error(f"Error loading dataset: {e}")

    st.stop()


# =========================================================
# 5. SIDEBAR FILTERS
# =========================================================

st.sidebar.title("🔎 Dashboard Filters")

st.sidebar.markdown(
    "Customize your business analytics using the filters below."
)

st.sidebar.divider()

# Seller State Filter

states = sorted(
    original_df["seller_state"]
    .dropna()
    .unique()
    .tolist()
)

selected_states = st.sidebar.multiselect(
    "📍 Select Seller State",
    options=states,
    default=states,
    help="Select one or multiple seller states."
)

# Date Filter

valid_dates = original_df[
    "order_purchase_timestamp"
].dropna()

if valid_dates.empty:

    st.error("No valid purchase dates found in the dataset.")

    st.stop()

min_date = valid_dates.min().date()
max_date = valid_dates.max().date()

st.sidebar.markdown("### 📅 Purchase Date Range")

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    help="Select the start and end dates."
)

if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:

        start_date, end_date = selected_dates

    elif len(selected_dates) == 1:

        start_date = end_date = selected_dates[0]

    else:

        start_date = min_date
        end_date = max_date

else:

    start_date = end_date = selected_dates


# =========================================================
# 6. APPLY FILTERS
# =========================================================

df = original_df.copy()

purchase_dates = df[
    "order_purchase_timestamp"
].dt.date

df = df[
    (purchase_dates >= start_date)
    & (purchase_dates <= end_date)
    & (df["seller_state"].isin(selected_states))
].copy()


if df.empty:

    st.warning(
        "No records match the selected filters. "
        "Please select at least one seller state "
        "or widen the purchase date range."
    )

    st.stop()


# =========================================================
# 7. HELPER FUNCTION FOR CHART DESIGN
# =========================================================

def style_chart(fig, height=420):

    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(
            family="Arial",
            size=12,
            color="#334155"
        ),
        title=dict(
            font=dict(
                size=18,
                color="#172554"
            ),
            x=0.02
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),
        hoverlabel=dict(
            bgcolor="#172554",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=False
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=False
    )

    return fig


# =========================================================
# 8. DASHBOARD HEADER
# =========================================================

st.markdown("""
<div class="dashboard-header">

    <h1>🛒 E-Commerce 360° Analytics</h1>

    <p class="subtitle">
        Interactive Business Intelligence Dashboard
    </p>

    <p class="description">
        Brazilian E-Commerce Dataset |
        Business Performance & Customer Insights
    </p>

</div>
""", unsafe_allow_html=True)

st.success("✅ Dataset connected successfully!")


# =========================================================
# 9. EXECUTIVE OVERVIEW
# =========================================================

st.divider()

st.header("📊 Executive Overview")

total_sales = df["price"].sum()

total_orders = df["order_id"].nunique()

total_customers = df["customer_unique_id"].nunique()

total_items = len(df)

avg_price = df["price"].mean()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Gross Item Sales",
    f"R$ {total_sales / 1000000:.2f}M"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Items Sold",
    f"{total_items / 1000:.2f}K"
)

col5.metric(
    "Avg Item Price",
    f"R$ {avg_price:.2f}"
)


# =========================================================
# 10. DATASET INFORMATION
# =========================================================

st.divider()

st.subheader("📁 Dataset Information")

info1, info2, info3 = st.columns(3)

info1.metric(
    "Total Records",
    f"{len(df):,}"
)

info2.metric(
    "Total Columns",
    f"{len(df.columns):,}"
)

info3.metric(
    "Unique Orders",
    f"{df['order_id'].nunique():,}"
)


# =========================================================
# 11. DATASET PREVIEW
# =========================================================

st.divider()

st.subheader("🔍 Dataset Preview")

st.caption(
    "Preview of the first 10 records from the filtered dataset."
)

st.dataframe(
    df.head(10),
    use_container_width=True,
    hide_index=True
)


# =========================================================
# 12. SALES ANALYSIS
# =========================================================

st.divider()

st.header("📈 Sales Analysis")

st.subheader("Monthly Gross Sales Trend")

monthly_sales = (
    df.groupby(
        df["order_purchase_timestamp"].dt.to_period("M")
    )["price"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = (
    monthly_sales["order_purchase_timestamp"]
    .astype(str)
)

fig = px.line(
    monthly_sales,
    x="Month",
    y="price",
    markers=True,
    title="Monthly Gross Sales Trend",
    labels={
        "Month": "Month",
        "price": "Gross Sales (BRL)"
    }
)

fig.update_traces(
    line=dict(
        color="#2563EB",
        width=3
    ),
    marker=dict(
        size=8,
        color="#1D4ED8"
    ),
    hovertemplate=(
        "%{x}<br>"
        "Sales: R$ %{y:,.2f}"
        "<extra></extra>"
    )
)

fig.update_layout(
    hovermode="x unified"
)

fig = style_chart(fig)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# 13. CATEGORY-WISE SALES
# =========================================================

st.subheader("🏷️ Sales by Product Category")

category_sales = (
    df.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

category_df = category_sales.reset_index()

category_df.columns = [
    "Category",
    "Sales"
]

fig = px.bar(
    category_df,
    x="Sales",
    y="Category",
    orientation="h",
    title="Top 10 Product Categories by Gross Sales",
    text_auto=".2s",
    color="Sales",
    color_continuous_scale="Blues",
    labels={
        "Sales": "Gross Sales (BRL)",
        "Category": "Product Category"
    }
)

fig.update_layout(
    yaxis={
        "categoryorder": "total ascending"
    },
    coloraxis_showscale=False
)

fig = style_chart(fig, 480)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# 14. CUSTOMER INSIGHTS
# =========================================================

st.divider()

st.header("👥 Customer Insights")

customer_count = (
    df.groupby("customer_unique_id")["order_id"]
    .nunique()
)

repeat_customers = (
    customer_count > 1
).sum()

one_time_customers = (
    customer_count == 1
).sum()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Customers",
    f"{len(customer_count):,}"
)

col2.metric(
    "Repeat Customers",
    f"{repeat_customers:,}"
)

col3.metric(
    "One-Time Customers",
    f"{one_time_customers:,}"
)


# Customer Purchase Behaviour

st.subheader("Customer Purchase Behaviour")

customer_df = pd.DataFrame({
    "Customer Type": [
        "One-Time Customers",
        "Repeat Customers"
    ],
    "Customers": [
        one_time_customers,
        repeat_customers
    ]
})

fig = px.pie(
    customer_df,
    names="Customer Type",
    values="Customers",
    title="Customer Purchase Behaviour",
    hole=0.50,
    color="Customer Type",
    color_discrete_map={
        "One-Time Customers": "#3B82F6",
        "Repeat Customers": "#10B981"
    }
)

fig.update_traces(
    textinfo="percent+label",
    textfont_size=13,
    hovertemplate=(
        "%{label}: %{value:,} customers "
        "(%{percent})"
    )
)

fig = style_chart(fig)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# 15. SELLER PERFORMANCE
# =========================================================

st.divider()

st.header("🏪 Seller Performance")

seller_sales = (
    df.groupby("seller_id")["price"]
    .sum()
    .sort_values(ascending=False)
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sellers",
    f"{df['seller_id'].nunique():,}"
)

col2.metric(
    "Total Seller Sales",
    f"R$ {df['price'].sum() / 1000000:.2f}M"
)

col3.metric(
    "Average Seller Sales",
    f"R$ {seller_sales.mean():,.2f}"
)


# Top Sellers

st.subheader("🏆 Top 10 Sellers by Gross Sales")

top_sellers = (
    seller_sales.head(10)
    .reset_index()
)

top_sellers.columns = [
    "Seller ID",
    "Sales"
]

fig = px.bar(
    top_sellers,
    x="Sales",
    y="Seller ID",
    orientation="h",
    title="Top 10 Sellers by Gross Sales",
    text_auto=".2s",
    color="Sales",
    color_continuous_scale="Blues",
    labels={
        "Sales": "Gross Sales (BRL)",
        "Seller ID": "Seller"
    }
)

fig.update_layout(
    yaxis={
        "categoryorder": "total ascending"
    },
    coloraxis_showscale=False
)

fig = style_chart(fig, 480)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# 16. STATE-WISE SELLER SALES
# =========================================================

st.subheader("📍 Sales by Seller State")

state_sales = (
    df.groupby("seller_state")["price"]
    .sum()
    .sort_values(ascending=False)
)

state_df = state_sales.reset_index()

state_df.columns = [
    "Seller State",
    "Sales"
]

fig = px.bar(
    state_df,
    x="Seller State",
    y="Sales",
    title="Gross Sales by Seller State",
    text_auto=".2s",
    color="Sales",
    color_continuous_scale="Blues",
    labels={
        "Seller State": "State",
        "Sales": "Gross Sales (BRL)"
    }
)

fig.update_layout(
    coloraxis_showscale=False
)

fig = style_chart(fig)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# 17. PAYMENTS ANALYSIS
# =========================================================

st.divider()

st.header("💳 Payments & Delivery Analysis")

st.subheader("Payment Method Analysis")

if PAYMENT_PATH.exists():

    try:

        payments = load_payments(str(PAYMENT_PATH))

        # Apply order filters when order_id is available.

        if "order_id" in payments.columns:

            filtered_order_ids = df["order_id"].unique()

            payments = payments[
                payments["order_id"].isin(filtered_order_ids)
            ].copy()

        if not payments.empty:

            payment_summary = (
                payments.groupby("payment_type")["payment_value"]
                .sum()
                .sort_values(ascending=False)
            )

            payment_df = payment_summary.reset_index()

            payment_df.columns = [
                "Payment Method",
                "Payment Value"
            ]

            fig = px.pie(
                payment_df,
                names="Payment Method",
                values="Payment Value",
                title="Payment Distribution by Value",
                hole=0.50,
                color_discrete_sequence=px.colors.qualitative.Set2
            )

            fig.update_traces(
                textinfo="percent+label",
                hovertemplate=(
                    "%{label}: R$ %{value:,.2f} "
                    "(%{percent})"
                )
            )

            fig = style_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning(
                "No payment records match the selected filters."
            )

    except Exception as e:

        st.warning(
            f"Unable to load payment analysis: {e}"
        )

else:

    st.warning(
        "Payment dataset not found. "
        "Please check payments_clean.csv."
    )


# =========================================================
# 18. DELIVERY PERFORMANCE
# =========================================================

st.subheader("🚚 Delivery Performance")

delivered = df.dropna(
    subset=[
        "order_purchase_timestamp",
        "order_delivered_customer_date"
    ]
).copy()

delivered["order_delivered_customer_date"] = pd.to_datetime(
    delivered["order_delivered_customer_date"],
    errors="coerce"
)

delivered = delivered.dropna(
    subset=["order_delivered_customer_date"]
)

delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Exclude invalid negative durations.

delivered = delivered[
    delivered["delivery_days"] >= 0
].copy()

delivery_by_order = (
    delivered.groupby("order_id")["delivery_days"]
    .first()
)

if not delivery_by_order.empty:

    avg_delivery = delivery_by_order.mean()

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Delivery Days",
        f"{avg_delivery:.2f} Days"
    )

    col2.metric(
        "Delivered Orders",
        f"{delivered['order_id'].nunique():,}"
    )

    # Delivery Distribution

    st.subheader("Delivery Time Distribution")

    fig = px.histogram(
        delivery_by_order.reset_index(),
        x="delivery_days",
        nbins=30,
        title="Distribution of Order Delivery Time",
        labels={
            "delivery_days": "Delivery Time (Days)",
            "count": "Number of Orders"
        },
        color_discrete_sequence=["#2563EB"]
    )

    fig.update_traces(
        marker_line_color="#FFFFFF",
        marker_line_width=1,
        hovertemplate=(
            "Delivery Time: %{x:.1f} days<br>"
            "Orders: %{y:,}"
            "<extra></extra>"
        )
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.warning(
        "No valid delivered orders found for the selected filters."
    )


# =========================================================
# 19. DOWNLOAD FILTERED DATA
# =========================================================

st.divider()

st.header("📥 Download Filtered Data")

st.write(
    "Download your filtered e-commerce dataset "
    "for further analysis."
)

csv_data = df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered CSV",
    data=csv_data,
    file_name="ecommerce_filtered_data.csv",
    mime="text/csv",
    use_container_width=False
)


# =========================================================
# 20. FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="
    background: #E2EAF5;
    padding: 25px;
    border-radius: 13px;
    text-align: center;
    margin-top: 20px;
">

    <h3 style="
        color: #172554;
        margin-bottom: 10px;
    ">
        🛒 E-Commerce 360° Analytics
    </h3>

    <p style="color: #475569;">
        Built with Python | SQL | Power BI | Streamlit | Plotly
    </p>

    <p style="
        color: #64748B;
        font-size: 13px;
    ">
        Data Analytics Portfolio Project | 2026
    </p>

</div>
""", unsafe_allow_html=True)
