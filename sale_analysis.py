import pandas as pd
df = pd.read_csv("sales_data.csv")

print("Dataset:")
print(df)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nTotal Revenue Column:")
df["revenue"] = df["price"] * df["quantity"]
print(df)

print("\nRevenue by Product:")
print(df.groupby("product")["revenue"].sum())

print("\nRevenue by Country:")
print(df.groupby("country")["revenue"].sum())
print('\nAverage price by Category:')
print(df.groupby('category')['price'].mean())
