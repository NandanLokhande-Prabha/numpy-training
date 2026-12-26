# Data Creation and Initial Inspection

import pandas as pd
import numpy as np

# 1. OVERVIEW OF PANDAS
print("\n===== 1. OVERVIEW OF PANDAS =====")

print("Pandas is a Python library used for data manipulation and analysis.")
print("It is widely used in Data Science and AI/ML.")

# 2. INSTALLATION AND IMPORT
print("\n===== 2. INSTALLATION =====")

print("Pandas imported successfully!")
print("Pandas Version:", pd.__version__)

# 3. CORE OBJECTS IN PANDAS
print("\n===== 3. CORE OBJECTS =====")

# Series
s = pd.Series([10, 20, 30, 40, 50])
print("\nSeries:")
print(s)

# DataFrame
data = {
    'Name': ['Amit', 'Rahul', 'Sneha', 'Priya', 'Raj'],
    'Age': [21, 22, 20, 23, 21],
    'Marks': [80, 85, 90, 75, 88]
}

df = pd.DataFrame(data)

print("\nDataFrame:")
print(df)

# Index
print("\nRow Index:")
print(df.index)

print("\nColumn Labels:")
print(df.columns)

# Data Types
print("\nData Types:")
print(df.dtypes)

# 4. CREATING DATA IN PANDAS
print("\n===== 4. CREATING DATA =====")

# Using List
list_data = [10, 20, 30, 40]
series_list = pd.Series(list_data)

print("\nSeries Using List:")
print(series_list)

# Using Dictionary
dict_data = {
    'Name': ['Amit', 'Rahul'],
    'Marks': [85, 90]
}

df_dict = pd.DataFrame(dict_data)

print("\nDataFrame Using Dictionary:")
print(df_dict)

# Using NumPy Array
array_data = np.array([100, 200, 300, 400])
series_array = pd.Series(array_data)

print("\nSeries Using NumPy Array:")
print(series_array)

# Using DataFrame
df_new = pd.DataFrame({
    'Student': ['A', 'B', 'C'],
    'Marks': [70, 80, 90]
})

print("\nDataFrame:")
print(df_new)

# 5. INITIAL INSPECTION OF DATA
print("\n===== 5. INITIAL INSPECTION =====")

# First 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Random rows
print("\nRandom 2 Rows:")
print(df.sample(2))

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Dataset Information
print("\nDataset Information:")
df.info()

# Column Data Types
print("\nColumn Data Types:")
print(df.dtypes)

print("\n===== MODULE 01 COMPLETED =====")
