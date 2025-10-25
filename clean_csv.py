import pandas as pd

# Read CSV safely
df = pd.read_csv("data/raw_data.csv", on_bad_lines='skip')

# Save cleaned version
df.to_csv("data/raw_data_clean.csv", index=False)

print("✅ Cleaned file saved as data/raw_data_clean.csv")
