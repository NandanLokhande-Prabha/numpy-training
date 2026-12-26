
import pandas as pd

# ------------------------------------
# MODULE 09: DATE AND TIME HANDLING
# ------------------------------------

# Sample dataset
data = {
    "Date": [
        "01-01-2026", "02-01-2026", "03-01-2026",
        "04-01-2026", "05-01-2026", "06-01-2026",
        "07-01-2026", "08-01-2026", "09-01-2026",
        "10-01-2026", "11-01-2026", "12-01-2026"
    ],
    "Sales": [
        1000, 1200, 1500, 1100,
        1800, 2000, 1700, 2200,
        2500, 2100, 2800, 3000
    ],
    "Orders": [
        10, 12, 15, 11, 18, 20,
        17, 22, 25, 21, 28, 30
    ]
}

df = pd.DataFrame(data)

print("\nORIGINAL DATASET")
print(df)

# ------------------------------------
# 1. DATETIME CONVERSION
# ------------------------------------

print("\n1. DATETIME CONVERSION")

df["Date"] = pd.to_datetime(
    df["Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print(df)
print("\nDate column data type:")
print(df["Date"].dtype)

# Handling invalid dates
test_dates = pd.Series([
    "01-01-2026",
    "invalid-date",
    "05-01-2026"
])

converted_dates = pd.to_datetime(
    test_dates,
    format="%d-%m-%Y",
    errors="coerce"
)

print("\nINVALID DATE HANDLING")
print(converted_dates)

# ------------------------------------
# 2. DATETIME ACCESSORS
# ------------------------------------

print("\n2. DATETIME ACCESSORS")

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["DayOfWeek"] = df["Date"].dt.dayofweek
df["Day_Name"] = df["Date"].dt.day_name()
df["Month_Name"] = df["Date"].dt.month_name()

print(df[[
    "Date", "Year", "Month", "Day",
    "DayOfWeek", "Day_Name", "Month_Name"
]])

# ------------------------------------
# 3. TIME-BASED INDEXING
# ------------------------------------

print("\n3. TIME-BASED INDEXING")

time_df = df.set_index("Date")

# Chronological sorting
time_df = time_df.sort_index()

print("\nDATETIME INDEX")
print(time_df.index)

# Date slicing
print("\nDATE SLICING")
print(time_df.loc["2026-01-03":"2026-01-08"])

# Select a particular month
print("\nJANUARY DATA")
print(time_df.loc["2026-01"])

# ------------------------------------
# 4. RESAMPLING
# ------------------------------------

print("\n4. RESAMPLING")

# Daily data to weekly sales
weekly_sales = time_df["Sales"].resample("W").sum()

print("\nWEEKLY SALES")
print(weekly_sales)

# Monthly summary
monthly_summary = time_df["Sales"].resample("ME").agg(
    ["sum", "mean", "max", "min"]
)

print("\nMONTHLY SALES SUMMARY")
print(monthly_summary)

# Weekly average orders
weekly_orders = time_df["Orders"].resample("W").mean()

print("\nWEEKLY AVERAGE ORDERS")
print(weekly_orders)

# ------------------------------------
# 5. WINDOW OPERATIONS
# ------------------------------------

print("\n5. WINDOW OPERATIONS")

# Rolling average
time_df["Rolling_Average"] = (
    time_df["Sales"].rolling(window=3).mean()
)

print("\nROLLING AVERAGE")
print(time_df[["Sales", "Rolling_Average"]])

# Expanding average
time_df["Expanding_Average"] = (
    time_df["Sales"].expanding().mean()
)

print("\nEXPANDING AVERAGE")
print(time_df[["Sales", "Expanding_Average"]])

# Previous day's sales
time_df["Previous_Sales"] = (
    time_df["Sales"].shift(1)
)

print("\nSHIFT OPERATION")
print(time_df[["Sales", "Previous_Sales"]])

# Percentage change
time_df["Growth_Percentage"] = (
    time_df["Sales"].pct_change() * 100
)

print("\nPERCENTAGE CHANGE")
print(time_df[["Sales", "Growth_Percentage"]])

# ------------------------------------
# FINAL RESULT
# ------------------------------------

print("\nFINAL DATASET")
print(time_df)

print("\nMODULE 09 COMPLETED SUCCESSFULLY!")
