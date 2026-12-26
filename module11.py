
import pandas as pd
import numpy as np
import os
import time

# ---------------------------------------
# MODULE 11: PERFORMANCE AND BEST PRACTICES
# ---------------------------------------

# 1. CREATE DATASET

data = {
    "Name": [
        "Amit", "Sneha", "Rahul", "Priya", "Rohit",
        "Neha", "Karan", "Pooja", "Vikas", "Anjali"
    ],

    "Department": [
        "IT", "HR", "IT", "Finance", "HR",
        "Finance", "IT", "HR", "Finance", "IT"
    ],

    "Age": [21, 22, 23, 21, 22, 24, 23, 21, 22, 23],

    "Marks": [85, 78, 65, 92, 45, 88, 35, 72, 95, 80],

    "Price": [100, 200, 150, 300, 250, 180, 120, 220, 350, 400],

    "Quantity": [2, 3, 1, 4, 2, 5, 3, 2, 1, 4]
}

df = pd.DataFrame(data)

print("\nORIGINAL DATASET")
print(df)

# ---------------------------------------
# 2. DATA TYPES AND MEMORY
# ---------------------------------------

print("\n1. DATA TYPES AND MEMORY")

# Check original data types
print("\nOriginal Data Types:")
print(df.dtypes)

# Memory usage
print("\nMemory Usage:")
print(df.memory_usage(deep=True))

memory_before = df.memory_usage(deep=True).sum()

print("\nMemory Before Optimization:")
print(memory_before / 1024, "KB")

# Convert repeated text into category
df["Department"] = df["Department"].astype("category")

# Convert Age into nullable integer
df["Age"] = df["Age"].astype("Int64")

print("\nOptimized Data Types:")
print(df.dtypes)

memory_after = df.memory_usage(deep=True).sum()

print("\nMemory After Optimization:")
print(memory_after / 1024, "KB")

print("\nMemory Saved:")
print((memory_before - memory_after) / 1024, "KB")

# ---------------------------------------
# 3. EFFICIENT OPERATIONS
# ---------------------------------------

print("\n2. EFFICIENT OPERATIONS")

# Vectorized calculation
df["Total"] = df["Price"] * df["Quantity"]

print("\nVectorized Total Calculation:")
print(df[["Name", "Price", "Quantity", "Total"]])

# Vectorized bonus calculation
df["Bonus"] = df["Total"] * 0.10

print("\nBonus Calculation:")
print(df[["Name", "Total", "Bonus"]])

# Conditional vectorized operation
df["Result"] = np.where(
    df["Marks"] >= 40,
    "Pass",
    "Fail"
)

print("\nPass or Fail:")
print(df[["Name", "Marks", "Result"]])

# ---------------------------------------
# 4. COPY AND ASSIGNMENT
# ---------------------------------------

print("\n3. COPY AND ASSIGNMENT")

# Create independent copy
new_df = df.copy()

# Modify copied DataFrame
new_df["Marks"] = new_df["Marks"] + 5

print("\nOriginal Marks:")
print(df[["Name", "Marks"]])

print("\nCopied DataFrame Marks:")
print(new_df[["Name", "Marks"]])

# Safe assignment using loc
df.loc[df["Marks"] < 40, "Result"] = "Needs Improvement"

print("\nUpdated Result:")
print(df[["Name", "Marks", "Result"]])

# ---------------------------------------
# 5. LARGE FILE HANDLING
# ---------------------------------------

print("\n4. LARGE FILE HANDLING")

# Export dataset to CSV
df.to_csv("student_data.csv", index=False)

# Read selected columns
selected_data = pd.read_csv(
    "student_data.csv",
    usecols=["Name", "Department", "Marks"]
)

print("\nSelected Columns:")
print(selected_data)

# Read CSV in chunks
print("\nReading Data in Chunks:")

for chunk in pd.read_csv(
    "student_data.csv",
    chunksize=3
):
    print("\nChunk:")
    print(chunk)

# Calculate total marks using chunks
total_marks = 0

for chunk in pd.read_csv(
    "student_data.csv",
    chunksize=3,
    usecols=["Marks"]
):
    total_marks += chunk["Marks"].sum()

print("\nTotal Marks Using Chunks:")
print(total_marks)

# Parquet export and import
df.to_parquet("student_data.parquet", index=False)

parquet_data = pd.read_parquet("student_data.parquet")

print("\nParquet Data:")
print(parquet_data.head())

# ---------------------------------------
# 6. REPRODUCIBILITY
# ---------------------------------------

print("\n5. REPRODUCIBILITY")

# Deterministic sorting
sorted_df = df.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True],
    kind="stable"
)

print("\nSorted Dataset:")
print(sorted_df[["Name", "Marks"]])

# Consistent text transformation
df["Name"] = df["Name"].str.strip().str.title()

print("\nStandardized Names:")
print(df["Name"])

# Validation checks
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

# Marks validation
assert df["Marks"].between(0, 100).all()

print("\nMarks Validation Successful!")

# Check expected columns
required_columns = [
    "Name", "Department", "Age", "Marks"
]

assert all(
    column in df.columns
    for column in required_columns
)

print("Required Column Validation Successful!")

# Reproducible random example
np.random.seed(42)

print("\nRandom Numbers:")
print(np.random.randint(1, 100, 5))

print("\nMODULE 11 COMPLETED SUCCESSFULLY!")
