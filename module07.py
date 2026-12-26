
import pandas as pd

# -----------------------------------
# MODULE 07: GROUPING AND AGGREGATION
# -----------------------------------

# Sample employee dataset
data = {
    "Name": [
        "Amit", "Sneha", "Rahul", "Priya", "Rohit",
        "Neha", "Karan", "Pooja", "Vikas", "Anjali"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance", "HR",
        "Finance", "IT", "HR", "Finance", "IT"
    ],
    "City": [
        "Pune", "Mumbai", "Pune", "Mumbai", "Pune",
        "Pune", "Mumbai", "Mumbai", "Pune", "Mumbai"
    ],
    "Salary": [
        50000, 40000, 60000, 55000, 45000,
        65000, 70000, 42000, 58000, 75000
    ],
    "Experience": [2, 3, 5, 4, 2, 6, 7, 3, 5, 8]
}

df = pd.DataFrame(data)

print("\nORIGINAL DATASET")
print(df)

# -----------------------------------
# 1. GROUPBY OPERATIONS
# -----------------------------------

print("\n1. GROUP BY DEPARTMENT")
group_single = df.groupby("Department")["Salary"].mean()
print(group_single)

print("\nGROUP BY DEPARTMENT AND CITY")
group_multiple = df.groupby(
    ["Department", "City"]
)["Salary"].mean()
print(group_multiple)

# -----------------------------------
# 2. AGGREGATION
# -----------------------------------

print("\n2. TOTAL SALARY BY DEPARTMENT")
print(df.groupby("Department")["Salary"].sum())

print("\nCOUNT OF SALARY VALUES")
print(df.groupby("Department")["Salary"].count())

print("\nTOTAL ROWS IN EACH DEPARTMENT")
print(df.groupby("Department").size())

print("\nAVERAGE SALARY")
print(df.groupby("Department")["Salary"].mean())

print("\nMULTIPLE AGGREGATIONS")
print(
    df.groupby("Department")["Salary"].agg(
        ["sum", "count", "mean", "min", "max"]
    )
)

# Named aggregation
print("\nNAMED AGGREGATION")
summary = df.groupby("Department").agg(
    Average_Salary=("Salary", "mean"),
    Total_Salary=("Salary", "sum"),
    Employee_Count=("Name", "count"),
    Average_Experience=("Experience", "mean")
)
print(summary)

# -----------------------------------
# 3. GROUP TRANSFORMATION
# -----------------------------------

print("\n3. GROUP-WISE AVERAGE SALARY")

df["Department_Avg_Salary"] = (
    df.groupby("Department")["Salary"].transform("mean")
)

print(df[["Name", "Department", "Salary",
          "Department_Avg_Salary"]])

# Group-wise normalization between 0 and 1
def normalize_group(group):
    value_range = group.max() - group.min()

    if value_range == 0:
        return pd.Series(0.0, index=group.index)

    return (group - group.min()) / value_range


df["Normalized_Salary"] = (
    df.groupby("Department")["Salary"].transform(normalize_group)
)

print("\nGROUP-WISE NORMALIZED SALARY")
print(df[["Name", "Department", "Salary",
          "Normalized_Salary"]])

# -----------------------------------
# 4. GROUP FILTERING
# -----------------------------------

print("\n4. DEPARTMENTS WITH AVERAGE SALARY ABOVE 50000")

filtered_data = df.groupby("Department").filter(
    lambda group: group["Salary"].mean() > 50000
)

print(filtered_data[["Name", "Department", "Salary"]])

# -----------------------------------
# 5. MULTI-INDEX RESULTS
# -----------------------------------

print("\n5. MULTI-INDEX GROUPED RESULT")

multi_index_result = df.groupby(
    ["Department", "City"]
)["Salary"].mean()

print(multi_index_result)

print("\nRESET INDEX RESULT")

normal_result = multi_index_result.reset_index()
print(normal_result)

# -----------------------------------
# FINAL GROUPED SUMMARY
# -----------------------------------

print("\nFINAL DEPARTMENT SUMMARY")

final_summary = df.groupby("Department").agg(
    Total_Employees=("Name", "count"),
    Average_Salary=("Salary", "mean"),
    Maximum_Salary=("Salary", "max"),
    Minimum_Salary=("Salary", "min")
).reset_index()

print(final_summary)

print("\nMODULE 07 COMPLETED SUCCESSFULLY!")
