import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("warehouse.db")

# --- 1️⃣ Total Sales ---
query1 = "SELECT ROUND(SUM(sales), 2) AS total_sales FROM sales_data;"
total_sales = pd.read_sql_query(query1, conn)
print("💰 Total Sales:")
print(total_sales, "\n")

# --- 2️⃣ Top 5 Most Profitable Products ---
query2 = """
SELECT product_name, ROUND(SUM(profit), 2) AS total_profit
FROM sales_data
GROUP BY product_name
ORDER BY total_profit DESC
LIMIT 5;
"""
top_products = pd.read_sql_query(query2, conn)
print("🏆 Top 5 Profitable Products:")
print(top_products, "\n")

# --- 3️⃣ Sales by Category ---
query3 = """
SELECT category, ROUND(SUM(sales), 2) AS category_sales
FROM sales_data
GROUP BY category
ORDER BY category_sales DESC;
"""
sales_by_category = pd.read_sql_query(query3, conn)
print("📊 Sales by Category:")
print(sales_by_category, "\n")

# --- 4️⃣ Average Discount ---
query4 = "SELECT ROUND(AVG(discount), 3) AS avg_discount FROM sales_data;"
avg_discount = pd.read_sql_query(query4, conn)
print("🎟️ Average Discount:")
print(avg_discount, "\n")

# ✅ Save top products to CSV
top_products.to_csv("data/top_products.csv", index=False)
print("📁 top_products.csv saved successfully in data/ folder.")

# Close connection
conn.close()
