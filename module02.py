
# ==========================================
# PANDAS TRAINING - MODULE 02
# DATA IMPORT AND EXPORT
# ==========================================

import pandas as pd
import numpy as np
import sqlite3
import json
import os

# Create a folder for output files
os.makedirs("pandas_data", exist_ok=True)

# Sample Dataset
data = {
    "Name": ["Amit", "Rahul", "Sneha", "Priya", "Raj"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [80, 85, 90, 75, 88],
    "City": ["Pune", "Mumbai", "Nashik", "Pune", "Nagpur"],
    "Date": ["2026-01-10", "2026-01-11",
             "2026-01-12", "2026-01-13", "2026-01-14"]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)


# ==========================================
# 6. CSV AND TEXT FILES
# ==========================================

print("\n===== 6. CSV AND TEXT FILES =====")

# Export CSV
df.to_csv("pandas_data/students.csv", index=False)

# Read CSV
csv_data = pd.read_csv("pandas_data/students.csv")
print("\nReading CSV:")
print(csv_data)

# Read text file with comma delimiter
df.to_csv("pandas_data/students.txt",
          sep="\t", index=False)

text_data = pd.read_table("pandas_data/students.txt")
print("\nReading Text File:")
print(text_data)

# Header and encoding examples
csv_data = pd.read_csv(
    "pandas_data/students.csv",
    header=0,
    encoding="utf-8"
)

print("\nCSV with Header and Encoding:")
print(csv_data)


# ==========================================
# 7. EXCEL FILES
# ==========================================

print("\n===== 7. EXCEL FILES =====")

# Export Excel
df.to_excel("pandas_data/students.xlsx",
            sheet_name="Students", index=False)

# Read Excel
excel_data = pd.read_excel(
    "pandas_data/students.xlsx",
    sheet_name="Students"
)

print("\nReading Excel:")
print(excel_data)

# ExcelWriter - Multiple Sheets
with pd.ExcelWriter("pandas_data/student_report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Students", index=False)
    df[["Name", "Marks"]].to_excel(
        writer, sheet_name="Marks", index=False
    )

print("\nExcel file with multiple sheets created!")


# ==========================================
# 8. JSON AND SQL
# ==========================================

print("\n===== 8. JSON AND SQL =====")

# Export JSON
df.to_json("pandas_data/students.json",
           orient="records", indent=4)

# Read JSON
json_data = pd.read_json("pandas_data/students.json")

print("\nReading JSON:")
print(json_data)

# Create SQLite Database Connection
connection = sqlite3.connect("pandas_data/students.db")

# Save DataFrame to SQL table
df.to_sql("students", connection,
          if_exists="replace", index=False)

# Read SQL Data
sql_data = pd.read_sql(
    "SELECT * FROM students", connection
)

print("\nReading SQL Data:")
print(sql_data)

connection.close()


# ==========================================
# 9. COLUMN PARSING
# ==========================================

print("\n===== 9. COLUMN PARSING =====")

# Select specific columns
selected_data = pd.read_csv(
    "pandas_data/students.csv",
    usecols=["Name", "Marks"]
)

print("\nSelected Columns:")
print(selected_data)

# Define Data Types
dtype_data = pd.read_csv(
    "pandas_data/students.csv",
    dtype={"Name": str, "Age": int, "Marks": int}
)

print("\nSpecified Data Types:")
print(dtype_data.dtypes)

# Convert Date Column
date_data = pd.read_csv(
    "pandas_data/students.csv",
    parse_dates=["Date"]
)

print("\nDate Parsing:")
print(date_data.dtypes)

# Handle Missing Values
missing_data = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Sneha"],
    "Marks": [80, "NA", 90]
})

missing_data.to_csv(
    "pandas_data/missing.csv", index=False
)

na_data = pd.read_csv(
    "pandas_data/missing.csv",
    na_values=["NA"]
)

print("\nHandling Missing Values:")
print(na_data)


# ==========================================
# 10. EXPORT FORMATS
# ==========================================

print("\n===== 10. EXPORT FORMATS =====")

# Export CSV
df.to_csv("pandas_data/export.csv", index=False)
print("CSV Exported Successfully!")

# Export Excel
df.to_excel("pandas_data/export.xlsx", index=False)
print("Excel Exported Successfully!")

# Export JSON
df.to_json("pandas_data/export.json",
           orient="records", indent=4)
print("JSON Exported Successfully!")

# Export Parquet
try:
    df.to_parquet(
        "pandas_data/export.parquet",
        index=False
    )
    print("Parquet Exported Successfully!")
except ImportError:
    print("Install pyarrow to export Parquet:")
    print("pip install pyarrow")


# ==========================================
# MODULE COMPLETED
# ==========================================

print("\n===== MODULE 02 COMPLETED =====")
