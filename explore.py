# Reflection Questions:
# Boolean acts like a filter that only keeps the rows that match a certain rule, like only showing rows where the region is "South."
# df["revenue"] gives you just one single list of numbers (a column), while df[["revenue"]] gives you a whole mini-table that happens to have just one column inside it. Using pandas is better because it uses code to do the work automatically. This makes it way faster, easy to repeat later, and much simpler to handle giant piles of information instead of doing everything by hand.
# --- Exercise 1 ---
import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# --- Exercise 3 ---
print(
    df.sort_values("revenue", ascending=False).head(5)
)

# --- Exercise 4 ---
big_south = df[
    (df["region"] == "South")
    & (df["revenue"] > 1000)
]

print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())

print(df["per_unit"].mean())

# --- Exercise 6 ---
print(df["region"].unique())

print(df["region"].value_counts())

# --- Exercise 7 ---
subset = df[["region", "product", "revenue"]]

print(subset.shape)

# --- Exercise 8 ---
df.to_csv("data/explored.csv", index=False)

print("explored.csv saved successfully")
