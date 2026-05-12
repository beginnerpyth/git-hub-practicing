import numpy as np
import pandas as pd

# Generate fake sales data
np.random.seed(42)

days = pd.date_range(start="2026-01-01", periods=30)

sales = np.random.randint(100, 1000, size=30)

df = pd.DataFrame({
    "Date": days,
    "Sales": sales
})

# Basic analysis
print(df.head())

print("\nAverage Sales:", df["Sales"].mean())
print("Max Sales:", df["Sales"].max())
print("Min Sales:", df["Sales"].min())

# Save result
df.to_csv("sales_data.csv", index=False)

print("\nCSV file generated successfully.")