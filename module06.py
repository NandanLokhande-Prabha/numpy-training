
# ==========================================
# PANDAS TRAINING - MODULE 06
# SORTING AND DESCRIPTIVE STATISTICS
# ==========================================

import pandas as pd
import numpy as np

# Create Sample Dataset

data = {
    "Name": ["Amit", "Rahul", "Sneha", "Priya",
             "Raj", "Karan", "Neha", "Vikas",
             "Pooja", "Rohit"],
    "Age": [21, 22, 20, 23, 21, 25, 22, 24, 20, 23],
    "Marks": [80, 85, 90, 75, 88, 95, 70, 82, 105, 78],
    "Study_Hours": [4, 5, 6, 3, 5, 8, 2, 4, 9, 3],
    "City": ["Pune", "Mumbai", "Pune", "Nashik",
             "Mumbai", "Pune", "Delhi", "Nashik",
             "Pune", "Delhi"]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)


# ==========================================
# 26. SORTING
# ==========================================

print("\n===== 26. SORTING =====")

# Sort by Marks - Ascending
print("\nMarks in Ascending Order:")
print(df.sort_values(by="Marks"))

# Sort by Marks - Descending
print("\nMarks in Descending Order:")
print(df.sort_values(by="Marks", ascending=False))

# Sort by Multiple Columns
print("\nSort by City and Marks:")
print(df.sort_values(by=["City", "Marks"]))

# Sort by Index
print("\nSort by Index:")
print(df.sort_index(ascending=False))

# Missing Values Example
missing_df = df.copy()
missing_df.loc[2, "Marks"] = np.nan

print("\nMissing Values Last:")
print(missing_df.sort_values(
    by="Marks", na_position="last"
))

print("\nMissing Values First:")
print(missing_df.sort_values(
    by="Marks", na_position="first"
))


# ==========================================
# 27. SUMMARY STATISTICS
# ==========================================

print("\n===== 27. SUMMARY STATISTICS =====")

# Describe
print("\nStatistical Summary:")
print(df.describe())

# Mean
print("\nAverage Marks:")
print(df["Marks"].mean())

# Median
print("\nMedian Marks:")
print(df["Marks"].median())

# Mode
print("\nMode of Marks:")
print(df["Marks"].mode())

# Standard Deviation
print("\nStandard Deviation:")
print(df["Marks"].std())

# Quantile
print("\n25th Percentile:")
print(df["Marks"].quantile(0.25))

print("\n50th Percentile:")
print(df["Marks"].quantile(0.50))

print("\n75th Percentile:")
print(df["Marks"].quantile(0.75))


# ==========================================
# 28. FREQUENCY ANALYSIS
# ==========================================

print("\n===== 28. FREQUENCY ANALYSIS =====")

# Value Counts
print("\nCity Frequency:")
print(df["City"].value_counts())

# Unique Values
print("\nUnique Cities:")
print(df["City"].unique())

# Number of Unique Values
print("\nNumber of Unique Cities:")
print(df["City"].nunique())

# Frequency of Marks
print("\nMarks Frequency:")
print(df["Marks"].value_counts())


# ==========================================
# 29. CORRELATION ANALYSIS
# ==========================================

print("\n===== 29. CORRELATION ANALYSIS =====")

# Select Numerical Columns
numeric_df = df.select_dtypes(include="number")

print("\nNumerical Data:")
print(numeric_df)

# Correlation
print("\nCorrelation Matrix:")
print(numeric_df.corr())

# Covariance
print("\nCovariance Matrix:")
print(numeric_df.cov())

# Correlation Between Marks and Study Hours
print("\nMarks and Study Hours Correlation:")
print(df["Marks"].corr(df["Study_Hours"]))


# ==========================================
# 30. OUTLIER INSPECTION
# ==========================================

print("\n===== 30. OUTLIER INSPECTION =====")

marks = df["Marks"]

# METHOD 1: IQR METHOD

Q1 = marks.quantile(0.25)
Q3 = marks.quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("\nIQR Method:")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

# Identify Outliers
iqr_outliers = df[
    (marks < lower_limit) |
    (marks > upper_limit)
]

print("\nIQR Outliers:")
print(iqr_outliers)


# METHOD 2: PERCENTILE METHOD

lower_percentile = marks.quantile(0.05)
upper_percentile = marks.quantile(0.95)

print("\nPercentile Method:")
print("5th Percentile:", lower_percentile)
print("95th Percentile:", upper_percentile)

percentile_outliers = df[
    (marks < lower_percentile) |
    (marks > upper_percentile)
]

print("\nPercentile Outliers:")
print(percentile_outliers)


# METHOD 3: Z-SCORE METHOD

mean = marks.mean()
std = marks.std()

df["Z_Score"] = (marks - mean) / std

print("\nZ-Scores:")
print(df[["Name", "Marks", "Z_Score"]])

# Identify Outliers using Z-score
z_outliers = df[df["Z_Score"].abs() > 3]

print("\nZ-Score Outliers:")
print(z_outliers)


# ==========================================
# FINAL DATASET
# ==========================================

print("\n===== FINAL DATASET =====")
print(df)

print("\n===== MODULE 06 COMPLETED =====")
