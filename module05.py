
# ==========================================
# PANDAS TRAINING - MODULE 05
# COLUMN OPERATIONS AND TRANSFORMATION
# ==========================================

import pandas as pd
import numpy as np

# Create Sample Dataset

data = {
    "Name": [" Amit ", "Rahul", "Sneha ", "Priya", "Raj"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [80, 85, 90, 35, 105],
    "Bonus": [5000, 4000, 6000, 3000, 4500],
    "City": ["Pune", "Mumbai", "Nashik", "Pune", "Nagpur"],
    "Grade": ["A", "B", "A", "C", "B"]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)


# ==========================================
# 21. CREATE AND MODIFY COLUMNS
# ==========================================

print("\n===== 21. CREATE AND MODIFY COLUMNS =====")

# Direct Assignment - Create Column
df["Department"] = "AI & DS"

print("\nNew Column:")
print(df)

# Modify Existing Column
df["Marks"] = df["Marks"] + 2

print("\nModified Marks:")
print(df)

# Using assign()
df = df.assign(
    Total_Bonus=df["Bonus"] + 1000
)

print("\nUsing assign():")
print(df)

# Rename Column
df = df.rename(
    columns={"Marks": "Score"}
)

print("\nRenamed Column:")
print(df)

# Drop Column
df = df.drop(columns=["Department"])

print("\nAfter Dropping Column:")
print(df)


# ==========================================
# 22. ARITHMETIC OPERATIONS
# ==========================================

print("\n===== 22. ARITHMETIC OPERATIONS =====")

# Addition
df["Total"] = df["Score"] + df["Bonus"]

print("\nAddition:")
print(df[["Name", "Score", "Bonus", "Total"]])

# Multiplication
df["Double_Score"] = df["Score"] * 2

print("\nMultiplication:")
print(df[["Name", "Score", "Double_Score"]])

# Division
df["Half_Score"] = df["Score"] / 2

print("\nDivision:")
print(df[["Name", "Score", "Half_Score"]])

# Vectorized Calculation
df["Percentage"] = (df["Score"] / 100) * 100

print("\nVectorized Calculation:")
print(df[["Name", "Percentage"]])

# Conditional Column
df["Result"] = np.where(
    df["Score"] >= 40, "Pass", "Fail"
)

print("\nConditional Column:")
print(df[["Name", "Score", "Result"]])

# Alignment
series1 = pd.Series([10, 20, 30], index=["A", "B", "C"])
series2 = pd.Series([5, 15, 25], index=["B", "C", "D"])

print("\nSeries Alignment:")
print(series1 + series2)


# ==========================================
# 23. MAPPING AND APPLYING
# ==========================================

print("\n===== 23. MAPPING AND APPLYING =====")

# Using map()
grade_mapping = {
    "A": "Excellent",
    "B": "Good",
    "C": "Average"
}

df["Grade_Description"] = df["Grade"].map(
    grade_mapping
)

print("\nUsing map():")
print(df[["Name", "Grade", "Grade_Description"]])

# Using apply()
df["Updated_Score"] = df["Score"].apply(
    lambda x: x + 5
)

print("\nUsing apply():")
print(df[["Name", "Score", "Updated_Score"]])

# Apply with Conditional Logic
df["Performance"] = df["Score"].apply(
    lambda x: "Excellent" if x >= 85
    else "Good" if x >= 60
    else "Needs Improvement"
)

print("\nPerformance:")
print(df[["Name", "Score", "Performance"]])


# ==========================================
# 24. TEXT PROCESSING
# ==========================================

print("\n===== 24. TEXT PROCESSING =====")

# Remove Extra Spaces
df["Name"] = df["Name"].str.strip()

print("\nAfter strip():")
print(df["Name"])

# Convert to Lowercase
df["City_Lower"] = df["City"].str.lower()

print("\nAfter lower():")
print(df["City_Lower"])

# Replace Text
df["City"] = df["City"].str.replace(
    "Pune", "Pune City"
)

print("\nAfter replace():")
print(df["City"])

# Contains
print("\nCities Containing 'Pune':")
print(df[df["City"].str.contains("Pune", case=False)])

# Split
df["Name_Parts"] = df["Name"].str.split()

print("\nAfter split():")
print(df[["Name", "Name_Parts"]])


# ==========================================
# 25. VALUE REPLACEMENT
# ==========================================

print("\n===== 25. VALUE REPLACEMENT =====")

# replace()
df["Grade"] = df["Grade"].replace({
    "A": "Excellent",
    "B": "Good",
    "C": "Average"
})

print("\nUsing replace():")
print(df[["Name", "Grade"]])

# where()
df["Valid_Score"] = df["Score"].where(
    df["Score"] <= 100, 100
)

print("\nUsing where():")
print(df[["Name", "Score", "Valid_Score"]])

# mask()
df["Masked_Score"] = df["Score"].mask(
    df["Score"] < 40, 0
)

print("\nUsing mask():")
print(df[["Name", "Score", "Masked_Score"]])

# clip()
df["Clipped_Score"] = df["Score"].clip(
    lower=0, upper=100
)

print("\nUsing clip():")
print(df[["Name", "Score", "Clipped_Score"]])


# ==========================================
# FINAL DATASET
# ==========================================

print("\n===== FINAL TRANSFORMED DATASET =====")
print(df)

print("\n===== MODULE 05 COMPLETED =====")
