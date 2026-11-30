"""
ISM2411 Lab 13 - First DataFrame - Retail Sales Explorer

Self-Assessment Answers:
1. Boolean filter in plain English:
   A boolean filter creates a True/False mask for every row based on a condition
   (like whether a row's region equals "South"), and then keeps only the rows
   where the condition evaluates to True.

2. df["revenue"] vs. df[["revenue"]]:
   df["revenue"] (single brackets) returns a 1D pandas Series containing the column
   values. df[["revenue"]] (double brackets) returns a 2D DataFrame containing that
   single column. This matters when you need DataFrame methods or structure (such as
   passing a list of columns, keeping table formatting, or chaining operations that
   expect a DataFrame).

3. Most compelling reason to choose pandas over Excel:
   Reproducibility and automation—once you write the pandas steps in a script, you
   can re-run the exact same cleaning, filtering, and export workflow on new or
   updated datasets in seconds without manual clicking or risking formula/copy-paste
   mistakes.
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