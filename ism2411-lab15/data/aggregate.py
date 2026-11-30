import pandas as pd

# Exercise 1
df = pd.read_csv("data/clean_sales.csv"), parse_dates=["order_date"]
print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = ["order_date"].dt.month

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

