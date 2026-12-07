import pandas as pd

# Exercise 1
df = pd.read_csv("data/clean_sales.csv"), parse_dates=["order_date"]
print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

# Exercise 2
df["month"] = ["order_date"].dt.month

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values('revenue', ascending=False))

import matplotlib.pyplot as plt
plt.figure(figsize=(10, 5))
plt.bar(by_region["region"],by_region["revenue"], color="#08a42c")
plt.title("Total Revenue by Region")



monthly = df.groupby('month')['revenue'].sum().reset_index()
plt.plot(monthly['month'], 
         monthly['revenue'],
         marker='o',
         linewidth=2,
         color='#60a5fa')

