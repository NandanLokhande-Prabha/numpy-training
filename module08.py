
import pandas as pd

# -----------------------------------------
# MODULE 08: COMBINING AND RESHAPING DATA
# -----------------------------------------

# =========================================
# 1. CONCATENATION
# =========================================

print("\n1. CONCATENATION")

df1 = pd.DataFrame({
    "Name": ["Amit", "Sneha"],
    "Marks": [80, 90]
})

df2 = pd.DataFrame({
    "Name": ["Rahul", "Priya"],
    "Marks": [75, 85]
})

# Vertical concatenation
vertical = pd.concat([df1, df2], axis=0, ignore_index=True)

print("\nVertical Concatenation:")
print(vertical)

# Horizontal concatenation
horizontal = pd.concat([df1, df2], axis=1)

print("\nHorizontal Concatenation:")
print(horizontal)


# =========================================
# 2. MERGE AND JOIN
# =========================================

print("\n2. MERGE AND JOIN")

employees = pd.DataFrame({
    "EmpID": [1, 2, 3],
    "Name": ["Amit", "Sneha", "Rahul"]
})

salary = pd.DataFrame({
    "EmpID": [1, 2, 4],
    "Salary": [40000, 50000, 60000]
})

# Inner merge
print("\nINNER JOIN:")
print(pd.merge(employees, salary, on="EmpID", how="inner"))

# Left merge
print("\nLEFT JOIN:")
print(pd.merge(employees, salary, on="EmpID", how="left"))

# Right merge
print("\nRIGHT JOIN:")
print(pd.merge(employees, salary, on="EmpID", how="right"))

# Outer merge
print("\nOUTER JOIN:")
print(pd.merge(employees, salary, on="EmpID", how="outer"))

# Join using indexes
emp_index = employees.set_index("EmpID")
salary_index = salary.set_index("EmpID")

print("\nJOIN USING INDEX:")
print(emp_index.join(salary_index, how="left"))


# =========================================
# 3. JOIN CHECKS AND VALIDATION
# =========================================

print("\n3. JOIN CHECKS")

# Check unique keys
print("\nEmployee IDs are unique:")
print(employees["EmpID"].is_unique)

# Validate one-to-one relationship
validated = pd.merge(
    employees,
    salary,
    on="EmpID",
    how="left",
    validate="one_to_one"
)

print("\nVALIDATED MERGE:")
print(validated)

# Indicator to identify matching records
checked = pd.merge(
    employees,
    salary,
    on="EmpID",
    how="outer",
    indicator=True
)

print("\nMERGE WITH INDICATOR:")
print(checked)

# Find unmatched records
print("\nLEFT ONLY RECORDS:")
print(checked[checked["_merge"] == "left_only"])

print("\nRIGHT ONLY RECORDS:")
print(checked[checked["_merge"] == "right_only"])


# =========================================
# 4. PIVOT OPERATIONS
# =========================================

print("\n4. PIVOT OPERATIONS")

marks = pd.DataFrame({
    "Name": ["Amit", "Amit", "Sneha", "Sneha", "Amit"],
    "Subject": ["Math", "Science", "Math", "Science", "Math"],
    "Marks": [80, 85, 90, 95, 100]
})

# Pivot requires unique Name-Subject combinations
unique_marks = marks.drop_duplicates(
    subset=["Name", "Subject"]
)

print("\nPIVOT:")
pivot_result = unique_marks.pivot(
    index="Name",
    columns="Subject",
    values="Marks"
)
print(pivot_result)

# Pivot table handles duplicate combinations
print("\nPIVOT TABLE:")
pivot_table_result = marks.pivot_table(
    index="Name",
    columns="Subject",
    values="Marks",
    aggfunc="mean"
)
print(pivot_table_result)

# Crosstab frequency table
print("\nCROSSTAB:")
cross_result = pd.crosstab(
    marks["Name"],
    marks["Subject"]
)
print(cross_result)


# =========================================
# 5. RESHAPING DATA
# =========================================

print("\n5. RESHAPING DATA")

wide_df = pd.DataFrame({
    "Name": ["Amit", "Sneha", "Rahul"],
    "Math": [80, 90, 75],
    "Science": [85, 95, 80]
})

print("\nWIDE FORMAT:")
print(wide_df)

# Melt: Wide to Long
long_df = wide_df.melt(
    id_vars="Name",
    var_name="Subject",
    value_name="Marks"
)

print("\nLONG FORMAT USING MELT:")
print(long_df)

# Stack: Columns to index
stacked = wide_df.set_index("Name").stack()

print("\nSTACK RESULT:")
print(stacked)

# Unstack: Index to columns
unstacked = stacked.unstack()

print("\nUNSTACK RESULT:")
print(unstacked)

print("\nMODULE 08 COMPLETED SUCCESSFULLY!")
