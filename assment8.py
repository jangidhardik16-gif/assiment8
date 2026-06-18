import pandas as pd

# -----------------------------------
# 1) Convert date strings to timeseries
# -----------------------------------

dates = ['2026-06-01', '2026-06-02', '2026-06-03']

ts = pd.to_datetime(dates)

print("1) Time Series")
print(ts)


# -----------------------------------
# 2) Merge and Join Operations
# -----------------------------------

df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Ram", "Shyam", "Mohan"]
})

df2 = pd.DataFrame({
    "ID": [2, 3, 4],
    "Marks": [85, 90, 95]
})

# Inner Merge
inner = pd.merge(df1, df2, on="ID", how="inner")

print("\nInner Merge")
print(inner)

# Left Join
left = pd.merge(df1, df2, on="ID", how="left")

print("\nLeft Join")
print(left)

print("\nMissing values become NaN where no match exists.")

# Right Join
right = pd.merge(df1, df2, on="ID", how="right")

print("\nRight Join")
print(right)

# Index-Based Join
df1_index = df1.set_index("ID")
df2_index = df2.set_index("ID")

index_join = df1_index.join(df2_index)

print("\nJoin using Index")
print(index_join)

# Multiple Keys Merge
emp1 = pd.DataFrame({
    "ID": [1, 2],
    "Dept": ["IT", "HR"],
    "Salary": [30000, 35000]
})

emp2 = pd.DataFrame({
    "ID": [1, 2],
    "Dept": ["IT", "HR"],
    "Bonus": [5000, 7000]
})

multi = pd.merge(
    emp1,
    emp2,
    on=["ID", "Dept"]
)

print("\nMerge using Multiple Keys")
print(multi)


# -----------------------------------
# 3) Concatenate and Merge
# -----------------------------------

dfA = pd.DataFrame({
    "ID": [1, 2],
    "Name": ["A", "B"]
})

dfB = pd.DataFrame({
    "ID": [3, 4],
    "Name": ["C", "D"]
})

dfC = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Score": [88, 91, 75, 80]
})

vertical = pd.concat([dfA, dfB])

print("\nVertical Concatenate")
print(vertical)

final_merge = pd.merge(
    vertical,
    dfC,
    on="ID"
)

print("\nMerged Result")
print(final_merge)


# -----------------------------------
# join() vs merge()
# -----------------------------------

print("\nDifference:")
print("join() → Uses index by default")
print("merge() → Uses columns and supports SQL-style joins")
print("join() → Simpler for index combination")
print("merge() → More flexible and powerful")