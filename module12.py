
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------------------
# MODULE 12: PANDAS FOR AI/ML WORKFLOWS
# -----------------------------------------

# 1. DATASET PREPARATION
# -----------------------------------------

# Student information
student_data = {
    "Student_ID": range(1, 21),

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

    "Attendance": [
        85, 90, 70, 95, 80,
        92, 65, 88, 72, 96,
        68, 91, 74, 94, 78,
        89, 66, 93, 76, 97
    ],

    "Graduation_Date": [
        "2026-05-15", "2026-05-15", "2026-06-10",
        "2026-05-15", "2026-06-10", "2026-05-15",
        "2026-06-10", "2026-05-15", "2026-06-10",
        "2026-05-15", "2026-06-10", "2026-05-15",
        "2026-06-10", "2026-05-15", "2026-06-10",
        "2026-05-15", "2026-06-10", "2026-05-15",
        "2026-06-10", "2026-05-15"
    ]
}

student_df = pd.DataFrame(student_data)

# Placement information stored separately
placement_data = {
    "Student_ID": range(1, 21),

    "Placement": [
        "Placed", "Placed", "Not Placed", "Placed",
        "Placed", "Placed", "Not Placed", "Placed",
        "Not Placed", "Placed", "Not Placed", "Placed",
        "Not Placed", "Placed", "Not Placed", "Placed",
        "Not Placed", "Placed", "Not Placed", "Placed"
    ]
}

placement_df = pd.DataFrame(placement_data)

# Combine datasets
df = pd.merge(
    student_df,
    placement_df,
    on="Student_ID",
    how="inner"
)

print("\nCOMBINED DATASET")
print(df.head())

# Clean column names
df.columns = df.columns.str.strip()

# Remove duplicate records
df = df.drop_duplicates()

# Introduce missing values for practice
df.loc[2, "CGPA"] = np.nan
df.loc[5, "Aptitude_Score"] = np.nan
df.loc[8, "Department"] = np.nan

print("\nMISSING VALUES")
print(df.isnull().sum())


# -----------------------------------------
# 2. FEATURE ENGINEERING
# -----------------------------------------

print("\nFEATURE ENGINEERING")

# Derived feature
df["Average_Score"] = (
    df["CGPA"] * 10 + df["Aptitude_Score"]
) / 2

# Datetime feature extraction
df["Graduation_Date"] = pd.to_datetime(
    df["Graduation_Date"]
)

df["Graduation_Month"] = (
    df["Graduation_Date"].dt.month
)

df["Graduation_Year"] = (
    df["Graduation_Date"].dt.year
)

# Remove original date after extracting useful features
df = df.drop(columns=["Graduation_Date"])

print("\nFEATURE-ENGINEERED DATASET")
print(df.head())


# -----------------------------------------
# 3. FEATURE AND TARGET SEPARATION
# -----------------------------------------

print("\nFEATURE AND TARGET SEPARATION")

# Input features
X = df.drop(
    columns=["Student_ID", "Name", "Placement"]
)

# Target variable
y = df["Placement"]

print("\nFEATURES (X)")
print(X.head())

print("\nTARGET (y)")
print(y.head())


# -----------------------------------------
# 4. TRAIN TEST SPLIT
# -----------------------------------------

print("\nTRAIN TEST SPLIT")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))


# -----------------------------------------
# 5. PREPROCESSING PIPELINE
# -----------------------------------------

print("\nPREPROCESSING PIPELINE")

# Identify numerical and categorical columns
numerical_columns = X.select_dtypes(
    include=["number"]
).columns.tolist()

categorical_columns = X.select_dtypes(
    include=["object", "category"]
).columns.tolist()

print("Numerical columns:", numerical_columns)
print("Categorical columns:", categorical_columns)

# Numerical preprocessing
numerical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine preprocessing
preprocessor = ColumnTransformer([
    ("numeric", numerical_pipeline, numerical_columns),
    ("categorical", categorical_pipeline, categorical_columns)
])

# Complete machine learning pipeline
model_pipeline = Pipeline([
    ("preprocessing", preprocessor),
    ("model", LogisticRegression(max_iter=1000))
])

# Fit ONLY on training data
model_pipeline.fit(X_train, y_train)

print("\nMODEL TRAINING COMPLETED!")


# -----------------------------------------
# 6. MODEL PREDICTION AND EVALUATION
# -----------------------------------------

print("\nMODEL PREDICTION")

predictions = model_pipeline.predict(X_test)

print("Actual Values:")
print(y_test.to_numpy())

print("\nPredicted Values:")
print(predictions)

print("\nMODEL ACCURACY:")
print(accuracy_score(y_test, predictions))

print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))


# -----------------------------------------
# 7. NUMPY CONVERSION
# -----------------------------------------

print("\nNUMPY CONVERSION")

X_array = X_train.to_numpy()
y_array = y_train.to_numpy()

print("Features NumPy Shape:", X_array.shape)
print("Target NumPy Shape:", y_array.shape)

print("\nMODULE 12 COMPLETED SUCCESSFULLY!")
