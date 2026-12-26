
# ==========================================
# PANDAS TRAINING - MODULE 04
# DATA INSPECTION AND CLEANING
# ==========================================

import pandas as pd
import numpy as np

# Create Sample Dataset
data = {
    "Name": ["Amit", "Rahul", "Sneha", "Priya",
             "Raj", "Amit", "Karan"],
    "Age": [21, 22, np.nan, 23, 21, 21, 25],
    "Marks": [80, np.nan, 90, 75, 88, 80, 110],
    "City": ["Pune", "mumbai", "Nashik", "PUNE",
             "Nagpur", "Pune", "Delhi"],
    "Date": ["2026-01-10", "2026-01-11",
             "2026-01-12", "2026-01-13",
             "2026-01-14", "2026-01-10",
             "Invalid"]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)


# ==========================================
# 16. MISSING VALUE DETECTION
# ==========================================

print("\n===== 16. MISSING VALUE DETECTION =====")

# Detect Missing Values
print("\nMissing Values:")
print(df.isna())

# Detect Non-Missing Values
print("\nNon-Missing Values:")
print(df.notna())

# Count Missing Values in Each Column
print("\nMissing Value Count:")
print(df.isna().sum())

# Total Missing Values
print("\nTotal Missing Values:")
print(df.isna().sum().sum())


# ==========================================
# 17. MISSING VALUE TREATMENT
# ==========================================

print("\n===== 17. MISSING VALUE TREATMENT =====")

# Remove Rows With Missing Values
print("\nDrop Missing Rows:")
print(df.dropna())

# Fill Missing Values With 0
print("\nFill Missing Values With 0:")
print(df.fillna(0))

# Fill Missing Age With Average
clean_df = df.copy()

clean_df["Age"] = clean_df["Age"].fillna(
    clean_df["Age"].mean()
)

print("\nFill Missing Age With Mean:")
print(clean_df)

# Forward Fill
print("\nForward Fill:")
print(df.ffill())

# Backward Fill
print("\nBackward Fill:")
print(df.bfill())


# ==========================================
# 18. DUPLICATE HANDLING
# ==========================================

print("\n===== 18. DUPLICATE HANDLING =====")

# Detect Duplicate Rows
print("\nDuplicate Records:")
print(df.duplicated())

# Count Duplicate Rows
print("\nTotal Duplicate Rows:")
print(df.duplicated().sum())

# Remove Duplicate Rows
unique_df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(unique_df)

# Remove Duplicates Based on Name
print("\nDuplicates Based on Name:")
print(df.drop_duplicates(subset=["Name"]))


# ==========================================
# 19. DATA TYPE CONVERSION
# ==========================================

print("\n===== 19. DATA TYPE CONVERSION =====")

# Create a Separate Dataset
type_df = pd.DataFrame({
    "Age": ["21", "22", "23"],
    "Marks": ["80", "90", "75"],
    "Date": ["2026-01-10", "2026-01-11",
             "2026-01-12"]
})

print("\nOriginal Data Types:")
print(type_df.dtypes)

# Convert Age to Integer
type_df["Age"] = type_df["Age"].astype(int)

# Convert Marks to Numeric
type_df["Marks"] = pd.to_numeric(type_df["Marks"])

# Convert Date to Datetime
type_df["Date"] = pd.to_datetime(type_df["Date"])

print("\nAfter Data Type Conversion:")
print(type_df)

print("\nNew Data Types:")
print(type_df.dtypes)


# ==========================================
# 20. DATA QUALITY
# ==========================================

print("\n===== 20. DATA QUALITY =====")

quality_df = df.copy()

# Correct Inconsistent City Names
quality_df["City"] = (
    quality_df["City"].str.strip().str.title()
)

print("\nCorrected City Names:")
print(quality_df["City"])

# Convert Age to Numeric
quality_df["Age"] = pd.to_numeric(
    quality_df["Age"], errors="coerce"
)

# Convert Marks to Numeric
quality_df["Marks"] = pd.to_numeric(
    quality_df["Marks"], errors="coerce"
)

# Check Valid Age Range
quality_df["Valid_Age"] = (
    quality_df["Age"].between(18, 60)
)

print("\nAge Range Validation:")
print(quality_df[["Name", "Age", "Valid_Age"]])

# Check Valid Marks Range
quality_df["Valid_Marks"] = (
    quality_df["Marks"].between(0, 100)
)

print("\nMarks Validation:")
print(quality_df[["Name", "Marks", "Valid_Marks"]])

# Convert Invalid Dates to Missing Values
quality_df["Date"] = pd.to_datetime(
    quality_df["Date"], errors="coerce"
)

print("\nDate Validation:")
print(quality_df[["Name", "Date"]])

# Final Dataset
print("\nFinal Data Quality Report:")
print(quality_df)

print("\n===== MODULE 04 COMPLETED =====")
