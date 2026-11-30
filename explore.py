"""
ISM2411 Lab 13 - First DataFrame - Retail Sales Explorer

**1. Boolean filter in plain English:**
A boolean filter checks each row to see if it meets a certain condition. It gives each row a True or False result, and only keeps the rows that are True. For example, it could filter a dataset to only show rows where the region is "South."

**2. df["revenue"] vs. df[["revenue"]]:**
Using `df["revenue"]` gives you a pandas Series, which is one-dimensional. Using `df[["revenue"]]` gives you a DataFrame, which is two-dimensional, even though it only contains one column. The difference matters when you need to keep the original table format or use operations that require a DataFrame.

**3. Most compelling reason to choose pandas over Excel:**
One of the biggest advantages of pandas is that it saves time through automation. Once you create a script, you can reuse the same steps to clean, filter, and organize new datasets without having to do everything manually. This also helps reduce mistakes that can happen when copying and pasting or using formulas in Excel.
"""

# Exercise 1: Load it
df = pd.read_csv("data/retail_sales.csv")
print("--- Exercise 1: Head, Shape, Columns, Dtypes ---")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Dtypes:\n", df.dtypes)

# Exercise 2: Filter by region
south = df[df["region"] == "South"]
print("\n--- Exercise 2: South Region ---")
print("South row count:", len(south))
print(south.head())

# Exercise 3: Top 5 by revenue
top_5_revenue = df.sort_values("revenue", ascending=False).head(5)
print("\n--- Exercise 3: Top 5 by Revenue ---")
print(top_5_revenue)

# Exercise 4: Two-condition filter
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("\n--- Exercise 4: South & Revenue > 1000 ---")
print("Big South row count:", len(big_south))
print(big_south.head())

# Exercise 5: A new column
df["per_unit"] = df["revenue"] / df["quantity"]
print("\n--- Exercise 5: per_unit Column & Mean ---")
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

# Exercise 6: Unique values
print("\n--- Exercise 6: Region Unique & Value Counts ---")
print("Unique regions:", df["region"].unique())
print("Region value counts:\n", df["region"].value_counts(dropna=False))

# Exercise 7: Select columns
subset_df = df[["region", "product", "revenue"]]
print("\n--- Exercise 7: Selected Columns Shape ---")
print("Subset shape:", subset_df.shape)

# Exercise 8: Save
df.to_csv("data/explored.csv", index=False)
print("\n--- Exercise 8: Saved data/explored.csv ---")
