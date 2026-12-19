# 🛒 E-Commerce 360° Analytics

### An End-to-End E-Commerce Business Intelligence & Data Analytics Project

<p align="center">
  <a href="https://ecommerce-360-analytics-fa6bvu6eld43vjhbszgxqs.streamlit.app/"><strong>🚀 Live Dashboard</strong></a> |
  <a href="https://github.com/Mousam25Aarya/Ecommerce-360-Analytics"><strong>💻 GitHub Repository</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" />
  <img src="https://img.shields.io/badge/SQL-SQLite-blue?logo=sqlite" />
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi" />
  <img src="https://img.shields.io/badge/Streamlit-Deployed-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/Plotly-Interactive-blue?logo=plotly" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📌 Project Overview

E-Commerce 360° Analytics is an end-to-end data analytics project built to explore and understand the business performance of an online retail platform using real-world e-commerce transaction data.

The project uses the **Brazilian E-Commerce Public Dataset by Olist** to analyze sales performance, customer purchasing behaviour, product categories, seller performance, payment methods and delivery operations.

The objective is to transform raw transaction data into meaningful business insights through data cleaning, exploratory data analysis, SQL queries, interactive visualizations and business intelligence dashboards.

This project demonstrates the complete analytics workflow — from raw data preparation to interactive dashboard deployment.

## 🚀 Live Dashboard

Explore the interactive dashboard here:

### 👉 [Open E-Commerce 360° Analytics Dashboard](https://ecommerce-360-analytics-fa6bvu6eld43vjhbszgxqs.streamlit.app/)

The dashboard allows users to explore business performance through interactive filters, KPI cards, charts and detailed analytical sections.

## 🎯 Project Objectives

- Analyze overall e-commerce sales and order performance.
- Understand customer purchasing behaviour and repeat purchases.
- Identify top-performing product categories.
- Evaluate seller performance and sales contribution.
- Analyze payment preferences and installment behaviour.
- Measure delivery performance and identify operational patterns.
- Perform customer segmentation using RFM analysis.
- Present business insights through Power BI and Streamlit dashboards.

## 📊 Key Business Metrics

The analysis covers approximately two years of historical transaction data (2016–2018).

| Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Orders with Items | 98,666 |
| Unique Customers (Item-Level Analysis) | 95,420 |
| Total Items Sold | 112,650 |
| Gross Item Sales | R$13.59 Million |
| Total Freight Value | R$2.25 Million |
| Average Item Price | R$120.65 |
| Delivery Rate | 97.02% |
| Average Delivery Time | 12.56 Days |

*Note: Gross item sales represent the sum of item prices. They should not be interpreted as net revenue or profit.*

## 📈 Key Analysis & Features

### 1. Sales & Revenue Analysis
- Overall gross item sales analysis.
- Monthly sales trends.
- Product category performance.
- Top-performing product categories.
- Average item price and sales distribution.

### 2. Customer Analytics
- Unique customer analysis.
- One-time versus repeat customer analysis.
- Customer purchasing behaviour.
- RFM (Recency, Frequency and Monetary) analysis.
- Customer segmentation and segment distribution.

**Customer segments include:**
- Champions
- Loyal Customers
- Potential Loyalists
- New Customers
- Need Attention
- At Risk
- Cannot Lose Them
- Hibernating

### 3. Seller Performance Analysis
- Seller-wise sales performance.
- Top-performing sellers.
- State-wise seller contribution.
- Seller sales concentration analysis.

### 4. Payment Analysis
- Payment method distribution.
- Credit card and boleto payment analysis.
- Installment behaviour.
- Payment value comparison.

### 5. Delivery & Operational Analysis
- Order delivery performance.
- Average delivery time.
- Delivery time distribution.
- Early and late delivery analysis.
- Freight and delivery relationship.

## 💡 Key Business Insights

Some important findings from the analysis:

1. **Sales Performance:** The platform generated approximately R$13.59 million in gross item sales across 112,650 items.

2. **Product Categories:** Health & Beauty, Watches & Gifts, and Bed, Bath & Table were among the leading categories by gross sales.

3. **Payment Preferences:** Credit cards accounted for approximately 78.34% of payment value, followed by boleto at 17.92%.

4. **Customer Retention:** The customer-table analysis showed a repeat purchase rate of approximately 3.12%, highlighting an opportunity to investigate customer retention.

5. **Seller Concentration:** Sellers from São Paulo contributed approximately 64.40% of seller-level sales.

6. **Delivery Performance:** Approximately 97.02% of orders were delivered, with an average delivery time of 12.56 days.

These findings can help businesses investigate customer retention opportunities, category performance, seller concentration and delivery operations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and data processing |
| Pandas | Data cleaning and manipulation |
| SQL | Database analysis and business queries |
| SQLite | Database storage and querying |
| Jupyter Notebook | Exploratory analysis and documentation |
| Power BI | Interactive business intelligence dashboards |
| Streamlit | Web-based interactive dashboard |
| Plotly | Interactive charts and visualizations |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Ecommerce-360-Analytics/
│
├── data/
│   ├── raw/
│   │   └── Original Olist datasets
│   │
│   └── processed/
│       ├── Cleaned datasets
│       ├── Master sales dataset
│       ├── Customer segmentation results
│       ├── Business insights and KPI files
│       └── ecommerce_360.db
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_analysis.ipynb
│   └── 04_customer_segmentation.ipynb
│
├── sql/
│   ├── 01_schema.sql
│   ├── 02_data_quality.sql
│   ├── 03_business_analysis.sql
│   └── 04_advanced_analysis.sql
│
├── reports/
│   ├── Ecommerce_360_Analytics_m.pbix
│   └── data_quality_findings.md
│
├── streamlit_app/
│   └── app.py
│
├── .gitignore
├── README.MD
└── requirements.txt
```

## 📊 Power BI Dashboard

The Power BI report contains five analytical pages:

| Dashboard Page | Description |
|---|---|
| Executive Overview | Overall business performance and KPIs |
| Sales & Product Analysis | Sales trends and category performance |
| Customer Insights | Customer behaviour and segmentation |
| Seller Performance | Seller and state-wise performance |
| Payments & Delivery | Payment preferences and delivery metrics |

The editable Power BI report is available in the `reports/` folder.

## 🧠 Data Analysis Workflow

The project follows a structured analytical workflow:

1. **Data Understanding:** Explored the raw datasets, tables, columns and relationships.
2. **Data Cleaning:** Handled missing values, duplicates, inconsistent records and data quality issues.
3. **Data Transformation:** Prepared cleaned datasets and created a consolidated master sales dataset.
4. **Exploratory Data Analysis:** Analyzed sales, products, customers, sellers, payments and deliveries.
5. **SQL Analysis:** Used SQL queries to perform business analysis and extract meaningful metrics.
6. **Customer Segmentation:** Applied RFM analysis to categorize customers based on purchasing behaviour.
7. **Dashboard Development:** Built interactive dashboards using Power BI and Streamlit.
8. **Deployment:** Published the Streamlit dashboard using Streamlit Community Cloud.

## 📦 Dataset

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** [Olist Brazilian E-Commerce Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains anonymized e-commerce information, including:

- Customers
- Orders
- Order items
- Payments
- Products
- Sellers
- Reviews
- Geolocation
- Product category translations

The data represents real-world Brazilian e-commerce transactions from 2016 to 2018.

**Currency:** Brazilian Real (R$)

## ⚙️ How to Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/Mousam25Aarya/Ecommerce-360-Analytics.git
```

### 2. Navigate to the project directory

```bash
cd Ecommerce-360-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run streamlit_app/app.py
```

The dashboard will open in your browser at the local Streamlit address.

*Note: The application uses the processed datasets available in the repository. Run it from the project root directory so the application can locate the data files.*

## 📚 Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Python Programming
- SQL Query Writing
- Database Management with SQLite
- KPI Development
- Customer Segmentation using RFM
- Business Intelligence and Data Visualization
- Power BI Dashboard Development
- Streamlit Application Development
- Business Insight Generation
- Git and GitHub

## 🔮 Future Improvements

- Add sales forecasting and trend prediction.
- Develop customer churn prediction models.
- Introduce more advanced customer behaviour analysis.
- Add automated data refresh and reporting.
- Expand the dashboard with additional business KPIs.

## 👩‍💻 Author

**Mousam Kumari**

B.Tech Computer Science & Engineering

GitHub: [@Mousam25Aarya](https://github.com/Mousam25Aarya)

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub!

**Thank you for visiting E-Commerce 360° Analytics!**

