
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------
# MODULE 10: EXPLORATORY DATA ANALYSIS
# ---------------------------------------

# 1. CREATE DATASET

data = {
    "Name": [
        "Amit", "Sneha", "Rahul", "Priya", "Rohit",
        "Neha", "Karan", "Pooja", "Vikas", "Anjali",
        "Akash", "Riya", "Sahil", "Meena", "Varun",
        "Kavya", "Om", "Isha", "Raj", "Simran"
    ],

    "Department": [
        "IT", "CS", "IT", "AIDS", "CS",
        "AIDS", "IT", "CS", "AIDS", "IT",
        "CS", "AIDS", "IT", "CS", "AIDS",
        "IT", "CS", "AIDS", "IT", "CS"
    ],

    "Gender": [
        "Male", "Female", "Male", "Female", "Male",
        "Female", "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female", "Male",
        "Female", "Male", "Female", "Male", "Female"
    ],

    "Age": [
        21, 22, 23, 21, 22, 23, 24, 21, 22, 23,
        21, 22, 24, 23, 22, 21, 23, 22, 24, 21
    ],

    "CGPA": [
        8.1, 8.5, 7.2, 9.0, 7.8,
        8.9, 6.5, 8.2, 7.5, 9.2,
        6.8, 8.7, 7.0, 9.1, 7.6,
        8.4, 6.9, 8.8, 7.3, 9.3
    ],

    "Aptitude_Score": [
        75, 85, 60, 90, 70,
        88, 45, 82, 65, 95,
        50, 87, 55, 92, 68,
        80, 48, 89, 58, 96
    ],

    "Placement": [
        "Placed", "Placed", "Not Placed", "Placed",
        "Placed", "Placed", "Not Placed", "Placed",
        "Not Placed", "Placed", "Not Placed", "Placed",
        "Not Placed", "Placed", "Not Placed", "Placed",
        "Not Placed", "Placed", "Not Placed", "Placed"
    ]
}

df = pd.DataFrame(data)

# Add missing values for demonstration
df.loc[3, "Age"] = None
df.loc[8, "CGPA"] = None

print("\nORIGINAL DATASET")
print(df)

# ---------------------------------------
# 2. DATASET PROFILING
# ---------------------------------------

print("\n1. DATASET PROFILING")

# Shape
print("\nDataset Shape:")
print(df.shape)

# Schema
print("\nDataset Information:")
df.info()

# Data types
print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Missing value percentage
print("\nMissing Value Percentage:")
print((df.isnull().mean() * 100).round(2))

# Numerical summary
print("\nNumerical Summary:")
print(df.describe())

# Categorical summary
print("\nCategorical Summary:")
print(df.describe(include="object"))

# ---------------------------------------
# 3. UNIVARIATE ANALYSIS
# ---------------------------------------

print("\n2. UNIVARIATE ANALYSIS")

# Frequency
print("\nDepartment Frequency:")
print(df["Department"].value_counts())

print("\nPlacement Frequency:")
print(df["Placement"].value_counts())

# Spread
print("\nCGPA Statistics:")
print(df["CGPA"].describe())

print("\nCGPA Mean:", df["CGPA"].mean())
print("CGPA Median:", df["CGPA"].median())
print("CGPA Standard Deviation:", df["CGPA"].std())
print("CGPA Minimum:", df["CGPA"].min())
print("CGPA Maximum:", df["CGPA"].max())

# Skewness
print("\nCGPA Skewness:")
print(df["CGPA"].skew())

# Outlier detection using IQR
Q1 = df["CGPA"].quantile(0.25)
Q3 = df["CGPA"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["CGPA"] < lower_limit) |
    (df["CGPA"] > upper_limit)
]

print("\nCGPA Outliers:")
print(outliers)

# ---------------------------------------
# 4. BIVARIATE ANALYSIS
# ---------------------------------------

print("\n3. BIVARIATE ANALYSIS")

# Scatter plot
print("\nCGPA and Aptitude Score Relationship:")

df.plot(
    kind="scatter",
    x="CGPA",
    y="Aptitude_Score",
    title="CGPA vs Aptitude Score"
)

plt.show()

# Correlation
print("\nCorrelation:")
print(df["CGPA"].corr(df["Aptitude_Score"]))

# Correlation matrix
print("\nCorrelation Matrix:")
print(df.corr(numeric_only=True))

# Cross-tabulation
print("\nDepartment vs Placement:")
print(pd.crosstab(
    df["Department"],
    df["Placement"]
))

# Cross-tabulation percentages
print("\nDepartment-wise Placement Percentage:")
print(pd.crosstab(
    df["Department"],
    df["Placement"],
    normalize="index"
) * 100)

# ---------------------------------------
# 5. DATA VISUALIZATION
# ---------------------------------------

print("\n4. DATA VISUALIZATION")

# Bar chart
df["Department"].value_counts().plot(
    kind="bar",
    title="Students by Department"
)

plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

# Histogram
df["CGPA"].hist(bins=6)

plt.title("CGPA Distribution")
plt.xlabel("CGPA")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Boxplot
df["Aptitude_Score"].plot(
    kind="box",
    title="Aptitude Score Boxplot"
)

plt.ylabel("Aptitude Score")
plt.tight_layout()
plt.show()

# Matplotlib histogram
plt.hist(df["CGPA"].dropna(), bins=6)

plt.title("Student CGPA Distribution")
plt.xlabel("CGPA")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

# ---------------------------------------
# 6. FEATURE RELATIONSHIPS
# ---------------------------------------

print("\n5. FEATURE RELATIONSHIPS")

# Target distribution
print("\nPlacement Target Distribution:")
print(df["Placement"].value_counts())

# Target percentages
print("\nPlacement Percentage:")
print(df["Placement"].value_counts(normalize=True) * 100)

# Department-wise placement comparison
print("\nDepartment-wise Placement:")
print(pd.crosstab(
    df["Department"],
    df["Placement"]
))

# Average CGPA by placement status
print("\nAverage CGPA by Placement:")
print(df.groupby("Placement")["CGPA"].mean())

# Average aptitude score by placement status
print("\nAverage Aptitude Score by Placement:")
print(df.groupby("Placement")["Aptitude_Score"].mean())

# Placement visualization
df["Placement"].value_counts().plot(
    kind="bar",
    title="Placement Distribution"
)

plt.xlabel("Placement Status")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

print("\nMODULE 10 COMPLETED SUCCESSFULLY!")
