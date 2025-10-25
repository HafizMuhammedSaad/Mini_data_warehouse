import sqlite3
import pandas as pd

conn = sqlite3.connect("warehouse.db")
df = pd.read_sql_query("SELECT * FROM sales_data LIMIT 5;", conn)
print(df.head())
conn.close()
