# Task 1: Retail Sales Data Preparation
import time
import numpy as np
import pandas as pd

# NumPy practice
numbers = np.array([10, 20, 30, 40, 50])
print("First three:", numbers[:3])          # slicing
print("Add 5 to each:", numbers + 5)        # broadcasting
print("Total:", numbers.sum())              # no loop needed

# 1. Load the three months and join them
jan = pd.read_csv("data/raw/sales_jan.csv")
feb = pd.read_csv("data/raw/sales_feb.csv")
mar = pd.read_excel("data/raw/sales_mar.xlsx")
stores = pd.read_csv("data/raw/stores.csv")
df = pd.concat([jan, feb, mar])

# 2. Check the problems
print(df.dtypes)
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# 3. Clean the data
df = df.drop_duplicates()
df["store"] = df["store"].str.strip().str.title()

# dates are written in two different styles
date1 = pd.to_datetime(df["date"].astype(str), format="%Y-%m-%d", errors="coerce")
date2 = pd.to_datetime(df["date"].astype(str), format="%d/%m/%Y", errors="coerce")
df["date"] = date1.fillna(date2)

# missing price: use the price of the same product
df["price"] = df["price"].fillna(df.groupby("product")["price"].transform("median"))
# missing quantity: use the middle value (median)
df["quantity_imputed"] = df["quantity"].isna()
df["quantity"] = df["quantity"].fillna(df["quantity"].median())

# new columns
df["revenue"] = df["price"] * df["quantity"]
df["month"] = df["date"].dt.month_name()
df["weekday"] = df["date"].dt.day_name()
df["category"] = df["product"].map({
    "Rice 5kg": "Grocery", "Cooking Oil 1L": "Grocery",
    "Shampoo": "Personal Care", "Soap Pack": "Personal Care",
    "T-Shirt": "Apparel", "Jeans": "Apparel",
    "Headphones": "Electronics", "Charger": "Electronics"})

# add the region of each store
df = df.merge(stores, on="store", how="left")
df.to_csv("data/clean/sales_clean.csv", index=False)

# 4. Five business questions
print("\nQ1. Revenue by store")
print(df.groupby("store")["revenue"].sum().sort_values(ascending=False))

print("\nQ2. Revenue by month")
print(df.groupby("month", sort=False)["revenue"].sum())

print("\nQ3. Top 5 products")
print(df.groupby("product")["revenue"].sum().nlargest(5))

print("\nQ4. Average daily revenue by weekday")
daily = df.groupby(["date", "weekday"])["revenue"].sum()
print(daily.groupby("weekday").mean().sort_values(ascending=False))

print("\nQ5. Revenue by region and category")
print(df.pivot_table(index="region", columns="category", values="revenue", aggfunc="sum"))

# 5. Loop vs vectorised speed
start = time.perf_counter()
result = []
for price, qty in zip(df["price"], df["quantity"]):
    result.append(price * qty)
loop_time = time.perf_counter() - start

start = time.perf_counter()
result = df["price"] * df["quantity"]
fast_time = time.perf_counter() - start

print("\nLoop time:", loop_time)
print("Vectorised time:", fast_time)
