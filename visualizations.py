import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# LOAD CLEANED DATA
# ==========================================

df = pd.read_csv("cleaned_sales.csv")

# Convert Order Date back to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])


# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)


# ==========================================
# 1. REVENUE BY ITEM TYPE
# ==========================================

revenue_by_item = (
    df.groupby("Item Type")["Total Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
revenue_by_item.plot(kind="bar")

plt.title("Revenue by Item Type")
plt.xlabel("Item Type")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/revenue_by_item.png", dpi=300)
plt.close()


# ==========================================
# 2. PROFIT BY ITEM TYPE
# ==========================================

profit_by_item = (
    df.groupby("Item Type")["Total Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
profit_by_item.plot(kind="bar")

plt.title("Profit by Item Type")
plt.xlabel("Item Type")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/profit_by_item.png", dpi=300)
plt.close()


# ==========================================
# 3. REVENUE BY REGION
# ==========================================

revenue_by_region = (
    df.groupby("Region")["Total Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
revenue_by_region.plot(kind="bar")

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/revenue_by_region.png", dpi=300)
plt.close()


# ==========================================
# 4. REVENUE BY SALES CHANNEL
# ==========================================

revenue_by_channel = (
    df.groupby("Sales Channel")["Total Revenue"]
    .sum()
)

plt.figure(figsize=(7, 5))
revenue_by_channel.plot(kind="bar")

plt.title("Revenue by Sales Channel")
plt.xlabel("Sales Channel")
plt.ylabel("Total Revenue")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("charts/revenue_by_channel.png", dpi=300)
plt.close()


# ==========================================
# 5. MONTHLY REVENUE TREND
# ==========================================

monthly_revenue = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Total Revenue"]
    .sum()
)

monthly_revenue.index = monthly_revenue.index.astype(str)

plt.figure(figsize=(12, 6))
monthly_revenue.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("charts/monthly_revenue.png", dpi=300)
plt.close()


print("==========================================")
print("ALL CHARTS CREATED SUCCESSFULLY")
print("==========================================")

print("1. revenue_by_item.png")
print("2. profit_by_item.png")
print("3. revenue_by_region.png")
print("4. revenue_by_channel.png")
print("5. monthly_revenue.png")