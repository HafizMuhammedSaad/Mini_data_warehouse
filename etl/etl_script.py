import pandas as pd
import sqlite3
import os

# ---------- STEP 1: Extract ----------
file_path = os.path.join("data", "raw_data_clean.csv")
df = pd.read_csv(file_path)

print("✅ Data extracted successfully!")
print(f"Rows: {len(df)}, Columns: {len(df.columns)}")

# ---------- STEP 2: Transform ----------
# (a) Column names ko lowercase aur underscore me convert karte hain
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

# (b) Duplicates aur null rows hata dete hain
df = df.drop_duplicates()
df = df.dropna()

print("✅ Data transformed successfully!")
print(f"Clean Rows: {len(df)}")

# ---------- STEP 3: Load ----------
# SQLite database connection
conn = sqlite3.connect("warehouse.db")

# Table create aur data insert
df.to_sql("sales_data", conn, if_exists="replace", index=False)

conn.close()
print("✅ ETL complete! Data loaded into warehouse.db")
