# ==========================================
# ISM2411 LAB 13
# First DataFrame - Retail Sales Explorer
# ==========================================

import pandas as pd


# ==========================================
# EXERCISE 1 - Load It
# ==========================================

print("\nEXERCISE 1 - Load It")

df = pd.read_csv("data/retail_sales.csv")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataFrame Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)


# ==========================================
# EXERCISE 2 - Filter by Region
# ==========================================

print("\nEXERCISE 2 - Filter by Region")

south = df[df["region"] == "South"]

print("Number of South rows:", len(south))

print("\nFirst 5 South rows:")
print(south.head())


# ==========================================
# EXERCISE 3 - Top 5 by Revenue
# ==========================================

print("\nEXERCISE 3 - Top 5 by Revenue")

top_five = df.sort_values("revenue", ascending=False).head(5)

print(top_five)


# ==========================================
# EXERCISE 4 - Two-Condition Filter
# ==========================================

print("\nEXERCISE 4 - Two-Condition Filter")

big_south = df[
    (df["region"] == "South") &
    (df["revenue"] > 1000)
]

print("Number of qualifying rows:", len(big_south))

print("\nFirst 5 qualifying rows:")
print(big_south.head())


# ==========================================
# EXERCISE 5 - A New Column
# ==========================================

print("\nEXERCISE 5 - A New Column")

df["per_unit"] = df["revenue"] / df["quantity"]

print("\nFirst 5 rows with new column:")
print(df.head())

print("\nAverage per-unit price:")
print(df["per_unit"].mean())


# ==========================================
# EXERCISE 6 - Unique Values
# ==========================================

print("\nEXERCISE 6 - Unique Values")

print("\nUnique Regions:")
print(df["region"].unique())

print("\nRegion Counts:")
print(df["region"].value_counts())


# ==========================================
# EXERCISE 7 - Select Columns
# ==========================================

print("\nEXERCISE 7 - Select Columns")

selected_columns = df[["region", "product", "revenue"]]

print(selected_columns)

print("\nSelected DataFrame Shape:")
print(selected_columns.shape)


# ==========================================
# EXERCISE 8 - Save
# ==========================================

print("\nEXERCISE 8 - Save")

df.to_csv("data/explored.csv", index=False)

print("File successfully saved to data/explored.csv")
