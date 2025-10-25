import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Mini Data Warehouse", page_icon="📊", layout="wide")

st.title("📈 Mini Data Warehouse Dashboard")
st.markdown("Explore your ETL results interactively!")

# Connect to DB
conn = sqlite3.connect("warehouse.db")

# --- SQL Query Box ---
st.subheader("💬 Run Custom SQL Query")
query = st.text_area("Write your SQL query below:", "SELECT * FROM sales_data LIMIT 5;")

if st.button("Run Query"):
    try:
        df = pd.read_sql_query(query, conn)
        st.success("✅ Query executed successfully!")
        st.dataframe(df)
    except Exception as e:
        st.error(f"❌ Error: {e}")

# --- Quick Stats ---
st.markdown("### 📊 Quick Insights")

col1, col2, col3, col4 = st.columns(4)

# 1️⃣ Total Sales
total_sales = pd.read_sql_query("SELECT ROUND(SUM(sales),2) AS total_sales FROM sales_data;", conn)
col1.metric("💰 Total Sales", f"${total_sales.iloc[0,0]:,.2f}")

# 2️⃣ Average Discount
avg_discount = pd.read_sql_query("SELECT ROUND(AVG(discount),3) AS avg_discount FROM sales_data;", conn)
col2.metric("🎟️ Average Discount", f"{avg_discount.iloc[0,0]*100:.1f}%")

# 3️⃣ Number of Orders
total_orders = pd.read_sql_query("SELECT COUNT(DISTINCT order_id) AS total_orders FROM sales_data;", conn)
col3.metric("🧾 Total Orders", f"{total_orders.iloc[0,0]:,}")

# 4️⃣ Total Profit
total_profit = pd.read_sql_query("SELECT ROUND(SUM(profit),2) AS total_profit FROM sales_data;", conn)
col4.metric("🏆 Total Profit", f"${total_profit.iloc[0,0]:,.2f}")

# --- Charts ---
st.markdown("### 📦 Sales by Category")
sales_by_category = pd.read_sql_query("""
    SELECT category, ROUND(SUM(sales), 2) AS sales
    FROM sales_data
    GROUP BY category
    ORDER BY sales DESC;
""", conn)
st.bar_chart(sales_by_category.set_index("category"))

st.markdown("### 🏅 Top 5 Profitable Products")
top_products = pd.read_sql_query("""
    SELECT product_name, ROUND(SUM(profit), 2) AS total_profit
    FROM sales_data
    GROUP BY product_name
    ORDER BY total_profit DESC
    LIMIT 5;
""", conn)
st.bar_chart(top_products.set_index("product_name"))

conn.close()
