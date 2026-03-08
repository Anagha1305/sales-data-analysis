import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
# connect to database
conn = psycopg2.connect(
    dbname="salesdb",
    user="postgres",
    password="admin123",
    host="localhost"
)

query = "SELECT * FROM sales"

df = pd.read_sql(query, conn)

print("Sales Data:\n")
print(df)

# total revenue
df["revenue"] = df["price"] * df["quantity"]

print("\nTotal Revenue:")
print(df["revenue"].sum())

# best selling product
best_product = df.groupby("product")["quantity"].sum().idxmax()

print("\nBest Selling Product:")
print(best_product)

# category revenue
print("\nRevenue by Category:")
print(df.groupby("category")["revenue"].sum())

conn.close()
top_products = df.groupby("product")["revenue"].sum().sort_values(ascending=False).head(3)

print("\nTop 3 Products:")
print(top_products)
# revenue by category chart

category_revenue = df.groupby("category")["revenue"].sum()

category_revenue.plot(kind="bar")

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.savefig("revenue_by_category.png")
plt.show()
daily_sales = df.groupby("sale_date")["revenue"].sum()

daily_sales.plot()

plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Revenue")

plt.savefig("daily_sales_trend.png")
plt.show()

