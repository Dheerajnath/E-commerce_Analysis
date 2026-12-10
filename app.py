import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="E-commerce Sales Analytics", page_icon="🛒", layout="wide")
DATA_PATH = Path(__file__).parent / "data" / "processed" / "ecommerce_sales_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    for col in ["Quantity", "Unit Price", "Discount", "Sales", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna(subset=["Order Date"])

st.title("🛒 E-commerce Sales Analytics")
st.caption("Sales performance | Product trends | Customer behaviour | Profitability")
df = load_data()

st.sidebar.header("Dashboard Filters")
min_date, max_date = df["Order Date"].min().date(), df["Order Date"].max().date()
date_range = st.sidebar.date_input("Order date range", (min_date, max_date),
                                   min_value=min_date, max_value=max_date)
regions = sorted(df["Region"].dropna().unique())
cities = sorted(df["City"].dropna().unique())
categories = sorted(df["Category"].dropna().unique())
payments = sorted(df["Payment Mode"].dropna().unique())
r = st.sidebar.multiselect("Region", regions, default=regions)
c = st.sidebar.multiselect("City", cities, default=cities)
cat = st.sidebar.multiselect("Category", categories, default=categories)
pay = st.sidebar.multiselect("Payment mode", payments, default=payments)

data = df.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]) + pd.Timedelta(days=1)
    data = data[(data["Order Date"] >= start) & (data["Order Date"] < end)]
data = data[data["Region"].isin(r) & data["City"].isin(c) &
            data["Category"].isin(cat) & data["Payment Mode"].isin(pay)]
if data.empty:
    st.warning("No records match these filters.")
    st.stop()

sales, profit = data["Sales"].sum(), data["Profit"].sum()
orders = data["Order ID"].nunique()
units = data["Quantity"].sum()
customers = data["Customer Name"].nunique()
repeat = int((data.groupby("Customer Name")["Order ID"].nunique() > 1).sum())
aov = sales / orders if orders else 0
margin = profit / sales * 100 if sales else 0

metrics = [
    ("Total Revenue", f"₹{sales:,.0f}"), ("Total Profit", f"₹{profit:,.0f}"),
    ("Total Orders", f"{orders:,}"), ("Units Sold", f"{units:,.0f}"),
    ("Unique Customers", f"{customers:,}"), ("Repeat Customers", f"{repeat:,}"),
    ("Average Order Value", f"₹{aov:,.0f}"), ("Profit Margin", f"{margin:.1f}%")
]
cols = st.columns(4)
for i, (label, value) in enumerate(metrics):
    cols[i % 4].metric(label, value)

left, right = st.columns(2)
with left:
    st.subheader("Monthly Revenue Trend")
    monthly = data.groupby(data["Order Date"].dt.to_period("M"))["Sales"].sum().reset_index()
    monthly["Month"] = monthly["Order Date"].astype(str)
    st.plotly_chart(px.line(monthly, x="Month", y="Sales", markers=True), use_container_width=True)
with right:
    st.subheader("Revenue by Category")
    category_sales = data.groupby("Category", as_index=False)["Sales"].sum()
    st.plotly_chart(px.pie(category_sales, names="Category", values="Sales", hole=.4),
                    use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Top 10 Products")
    products = data.groupby("Product Name", as_index=False)["Sales"].sum().nlargest(10, "Sales")
    st.plotly_chart(px.bar(products.sort_values("Sales"), x="Sales", y="Product Name",
                           orientation="h"), use_container_width=True)
with right:
    st.subheader("Top 10 Cities")
    city_sales = data.groupby("City", as_index=False)["Sales"].sum().nlargest(10, "Sales")
    st.plotly_chart(px.bar(city_sales.sort_values("Sales"), x="Sales", y="City",
                           orientation="h"), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Profit by Category")
    pc = data.groupby("Category", as_index=False)["Profit"].sum()
    st.plotly_chart(px.bar(pc, x="Category", y="Profit", color="Category"),
                    use_container_width=True)
with right:
    st.subheader("Payment Mode Distribution")
    pm = data.groupby("Payment Mode", as_index=False)["Order ID"].nunique()
    pm = pm.rename(columns={"Order ID": "Orders"})
    st.plotly_chart(px.pie(pm, names="Payment Mode", values="Orders", hole=.4),
                    use_container_width=True)

st.subheader("Repeat Customer Analysis")
customer_orders = data.groupby("Customer Name")["Order ID"].nunique()
customer_type = pd.DataFrame({
    "Customer Type": ["One-time", "Repeat"],
    "Customers": [(customer_orders == 1).sum(), (customer_orders > 1).sum()]
})
st.plotly_chart(px.bar(customer_type, x="Customer Type", y="Customers",
                       color="Customer Type"), use_container_width=True)

st.subheader("Filtered Sales Records")
st.dataframe(data.sort_values("Order Date", ascending=False), use_container_width=True,
             hide_index=True)
st.download_button("Download filtered CSV", data.to_csv(index=False).encode("utf-8"),
                   "ecommerce_filtered_sales.csv", "text/csv")
st.caption("This initial version reads the cleaned CSV. We will connect the dashboard to MySQL in the database integration step. Return rate is omitted because the supplied dataset has no return-status field.")
