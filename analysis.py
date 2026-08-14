import pandas as pd

# ==========================================
# STEP 1: LOAD DATA
# ==========================================

df = pd.read_csv("sales.csv")

print("Original dataset shape:", df.shape)


# ==========================================
# STEP 2: REMOVE DUPLICATES
# ==========================================

duplicates = df.duplicated().sum()
print("Duplicate rows:", duplicates)

df = df.drop_duplicates()


# ==========================================
# STEP 3: CHECK MISSING VALUES
# ==========================================

print("\nMissing values:")
print(df.isnull().sum())


# ==========================================
# STEP 4: CONVERT DATE COLUMNS
# ==========================================

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])


# ==========================================
# STEP 5: CHECK DATA TYPES
# ==========================================

print("\nData types after cleaning:")
print(df.dtypes)


# ==========================================
# STEP 6: CREATE NEW DATE COLUMNS
# ==========================================

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%B")


# ==========================================
# STEP 7: CHECK FINAL DATA
# ==========================================

print("\nCleaned dataset shape:", df.shape)

print("\nFirst 5 cleaned rows:")
print(df.head())


# ==========================================
# STEP 8: SAVE CLEANED DATA
# ==========================================

df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved as cleaned_sales.csv")

# ==========================================
# STEP 9: KEY PERFORMANCE INDICATORS
# ==========================================

total_revenue = df["Total Revenue"].sum()
total_cost = df["Total Cost"].sum()
total_profit = df["Total Profit"].sum()
total_units = df["Units Sold"].sum()
total_orders = df["Order ID"].nunique()

average_order_value = total_revenue / total_orders


print("\n==========================================")
print("KEY PERFORMANCE INDICATORS")
print("==========================================")

print(f"Total Revenue     : ${total_revenue:,.2f}")
print(f"Total Cost        : ${total_cost:,.2f}")
print(f"Total Profit      : ${total_profit:,.2f}")
print(f"Total Units Sold  : {total_units:,}")
print(f"Total Orders      : {total_orders:,}")
print(f"Average Order Value: ${average_order_value:,.2f}")


# ==========================================
# STEP 10: REVENUE BY ITEM TYPE
# ==========================================

revenue_by_item = (
    df.groupby("Item Type")["Total Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==========================================")
print("REVENUE BY ITEM TYPE")
print("==========================================")

print(revenue_by_item)


# ==========================================
# STEP 11: PROFIT BY ITEM TYPE
# ==========================================

profit_by_item = (
    df.groupby("Item Type")["Total Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==========================================")
print("PROFIT BY ITEM TYPE")
print("==========================================")

print(profit_by_item)


# ==========================================
# STEP 12: REVENUE BY REGION
# ==========================================

revenue_by_region = (
    df.groupby("Region")["Total Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==========================================")
print("REVENUE BY REGION")
print("==========================================")

print(revenue_by_region)


# ==========================================
# STEP 13: REVENUE BY SALES CHANNEL
# ==========================================

revenue_by_channel = (
    df.groupby("Sales Channel")["Total Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==========================================")
print("REVENUE BY SALES CHANNEL")
print("==========================================")

print(revenue_by_channel)


# ==========================================
# STEP 14: MONTHLY REVENUE
# ==========================================

monthly_revenue = (
    df.groupby("Month Name")["Total Revenue"]
    .sum()
)

print("\n==========================================")
print("MONTHLY REVENUE")
print("==========================================")

print(monthly_revenue)