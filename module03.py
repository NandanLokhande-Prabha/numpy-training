
# ==========================================
# PANDAS TRAINING - MODULE 03
# SELECTION, INDEXING AND FILTERING
# ==========================================

import pandas as pd

# Create Sample Dataset
data = {
    "Name": ["Amit", "Rahul", "Sneha", "Priya", "Raj"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [80, 85, 90, 75, 88],
    "City": ["Pune", "Mumbai", "Nashik", "Pune", "Nagpur"]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)


# ==========================================
# 11. COLUMN SELECTION
# ==========================================

print("\n===== 11. COLUMN SELECTION =====")

# Single Column
print("\nSingle Column - Name:")
print(df["Name"])

# Multiple Columns
print("\nMultiple Columns - Name and Marks:")
print(df[["Name", "Marks"]])


# ==========================================
# 12. LABEL INDEXING - loc[] AND at[]
# ==========================================

print("\n===== 12. LABEL INDEXING =====")

# Select row using label
print("\nFirst Row:")
print(df.loc[0])

# Select specific row and column
print("\nName of First Student:")
print(df.loc[0, "Name"])

# Select multiple rows and columns
print("\nMultiple Rows and Columns:")
print(df.loc[0:2, ["Name", "Marks"]])

# Access single value using at
print("\nSingle Value Using at:")
print(df.at[0, "Marks"])


# ==========================================
# 13. POSITION INDEXING - iloc[] AND iat[]
# ==========================================

print("\n===== 13. POSITION INDEXING =====")

# First Row
print("\nFirst Row:")
print(df.iloc[0])

# First Row and Second Column
print("\nFirst Row and Second Column:")
print(df.iloc[0, 1])

# Multiple Rows
print("\nFirst Three Rows:")
print(df.iloc[0:3])

# Single Value Using iat
print("\nSingle Value Using iat:")
print(df.iat[0, 2])


# ==========================================
# 14. BOOLEAN FILTERING
# ==========================================

print("\n===== 14. BOOLEAN FILTERING =====")

# Marks Greater Than 80
print("\nStudents With Marks Greater Than 80:")
print(df[df["Marks"] > 80])

# Multiple Conditions - AND
print("\nAge Greater Than 20 AND Marks Greater Than 80:")
print(df[(df["Age"] > 20) & (df["Marks"] > 80)])

# Multiple Conditions - OR
print("\nAge Less Than 21 OR Marks Greater Than 85:")
print(df[(df["Age"] < 21) | (df["Marks"] > 85)])

# Using isin()
print("\nStudents From Pune and Mumbai:")
print(df[df["City"].isin(["Pune", "Mumbai"])])

# Using between()
print("\nMarks Between 80 and 90:")
print(df[df["Marks"].between(80, 90)])

# Using query()
print("\nStudents With Marks Greater Than 80:")
print(df.query("Marks > 80"))


# ==========================================
# 15. INDEX OPERATIONS
# ==========================================

print("\n===== 15. INDEX OPERATIONS =====")

# set_index()
print("\nSetting Name as Index:")
new_df = df.set_index("Name")
print(new_df)

# reset_index()
print("\nResetting Index:")
reset_df = new_df.reset_index()
print(reset_df)

# reindex()
print("\nReindexing Rows:")
reindexed_df = df.reindex([2, 0, 1, 3, 4])
print(reindexed_df)


# ==========================================
# MODULE COMPLETED
# ==========================================

print("\n===== MODULE 03 COMPLETED =====")
