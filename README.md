# E-Commerce Sales Analysis Dashboard

An interactive data analytics project that analyzes e-commerce sales data using **Python, Pandas, MySQL, and Streamlit** to identify sales trends, product performance, customer purchasing patterns, and regional insights.

## Project Overview

E-commerce businesses generate large volumes of sales data. Analyzing raw data manually can make it difficult to identify trends and understand business performance.

This project aims to transform raw sales data into meaningful business insights through data cleaning, SQL-based data management, Python analysis, and an interactive dashboard.

## Objectives

- Analyze overall e-commerce sales and profit.
- Identify top-performing products and categories.
- Understand regional sales performance.
- Analyze monthly and yearly sales trends.
- Explore customer purchasing patterns.
- Present insights through an interactive dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| MySQL | Database management |
| SQL | Data retrieval and analysis |
| Streamlit | Interactive dashboard |
| Matplotlib / Plotly | Data visualization |

## Dataset Information

The project uses an e-commerce sales CSV dataset.

**Dataset period:** October 2023 – September 2025

The dataset contains 18 columns:

- Index
- Order ID
- Order Date
- Customer Name
- Region
- City
- Category
- Sub-Category
- Product Name
- Quantity
- Unit Price
- Discount
- Sales
- Profit
- Payment Mode
- Year
- Month
- Year-Month

## Project Workflow

1. **Data Collection:** Load the e-commerce sales CSV dataset.
2. **Data Cleaning:** Inspect missing values, duplicate records, data types, and inconsistent values.
3. **Database Creation:** Create a MySQL database named `ecommerce_sales`.
4. **Data Storage:** Import the cleaned dataset into the MySQL `sales` table.
5. **Data Analysis:** Use Python and SQL to analyze sales performance.
6. **Dashboard Development:** Build an interactive dashboard using Streamlit.
7. **Visualization:** Display KPIs, charts, trends, and business insights.

## Database Details

- **Database Name:** `ecommerce_sales`
- **Table Name:** `sales`

The table is designed to store order details, customer information, product information, sales, discounts, profit, and payment methods.

## Planned Dashboard Features

- Total Sales
- Total Profit
- Total Orders
- Total Quantity Sold
- Monthly Sales Trends
- Category-wise Sales Analysis
- Region-wise Sales Performance
- Top 10 Products
- Payment Mode Analysis
- Interactive Filters

## Project Structure

```text
Ecommerce_Sales_Analysis/
├── data/
│   └── ecommerce_sales_cleaned.csv
├── import_to_mysql.py
├── data_quality_check.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The folder structure may be adjusted as development progresses.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd Ecommerce_Sales_Analysis
```

### 3. Install Required Libraries

```bash
pip install pandas mysql-connector-python streamlit matplotlib plotly
```

### 4. Configure MySQL

Create the database:

```sql
CREATE DATABASE ecommerce_sales;
```

Create the required `sales` table and configure your MySQL connection credentials in the Python configuration. Do not commit passwords or credentials to GitHub.

### 5. Run the Data Import Script

```bash
python import_to_mysql.py
```

### 6. Run the Dashboard

After `app.py` is implemented:

```bash
streamlit run app.py
```

## Current Development Status

- [x] Dataset selected
- [x] Python environment configured
- [x] MySQL database created
- [x] MySQL sales table created
- [x] Separate MySQL user configured for the project
- [ ] Data quality validation completed
- [ ] CSV data successfully imported into MySQL
- [ ] SQL analysis queries implemented
- [ ] Streamlit dashboard developed
- [ ] Dashboard testing completed

## Future Enhancements

- Add real-time sales monitoring.
- Implement sales forecasting.
- Add customer segmentation.
- Develop predictive analytics to support business decisions.
- Deploy the dashboard online.

## Author

**B.Tech – Computer Science and Engineering (Data Analytics)**

E-Commerce Sales Analysis Dashboard

---

**Note:** This project is under development. Features and results will be updated as implementation progresses.
