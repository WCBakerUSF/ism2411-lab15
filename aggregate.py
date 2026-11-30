import pandas as pd

# Exercise 1
df = pd.read_csv("data/clean_sales.csv"), parse_dates=["order_date"]
print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = ["order_date"].dt.month

#print(df.info())
