from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = Path("data/Sample - Superstore.csv")
CLEAN_PATH = Path("data/superstore_cleaned.csv")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

# 1. Load & standardize column names
df = pd.read_csv(DATA_PATH, encoding="latin1")
df.columns = [c.strip() for c in df.columns]

# 2. Cleaning
before_rows = len(df)
df = df.drop_duplicates().copy()

df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")
df = df.dropna(subset=["Order Date", "Sales", "Profit", "Category", "Region", "Product Name"])

for col in ["Sales", "Profit", "Quantity", "Discount"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df["Order_Year"] = df["Order Date"].dt.year
df["Order_Month"] = df["Order Date"].dt.to_period("M").astype(str)
df["Profit_Margin_Pct"] = np.where(
    df["Sales"] > 0, (df["Profit"] / df["Sales"]) * 100, 0.0
)

df.to_csv(CLEAN_PATH, index=False)

# 3. Core KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique() if "Order ID" in df.columns else len(df)
aov = total_sales / total_orders if total_orders else 0.0
overall_margin = (total_profit / total_sales) * 100 if total_sales else 0.0

print(f"Rows: {before_rows} -> {len(df)} (after dedup & dropna)")
print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Unique Orders: {total_orders:,}")
print(f"AOV: {aov:,.2f}")
print(f"Overall Profit Margin %: {overall_margin:.2f}%")

# 4. Aggregations
monthly = df.groupby("Order_Month", as_index=False)[["Sales", "Profit"]].sum()

top_products = (
    df.groupby("Product Name", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(10)
)

loss_makers = (
    df.groupby("Product Name", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Profit", ascending=True)
    .head(5)
)

category_perf = (
    df.groupby("Category", as_index=False)[["Sales", "Profit", "Quantity"]]
    .sum()
    .sort_values("Sales", ascending=False)
)

region_perf = (
    df.groupby("Region", as_index=False)[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
)

# 5. Charts
plt.style.use("seaborn-v0_8-whitegrid")

# Chart 1: Monthly Revenue Trend
fig, ax = plt.subplots(figsize=(11, 4.5))
ax.plot(monthly["Order_Month"], monthly["Sales"], marker="o", linewidth=2, label="Sales")
ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.savefig(OUT_DIR / "01_monthly_revenue_trend.png", dpi=200)
plt.close()

# Chart 2: Top 10 Products by Sales
fig, ax = plt.subplots(figsize=(10, 5))
tp = top_products.iloc[::-1]
ax.barh(tp["Product Name"], tp["Sales"])
ax.set_title("Top 10 Products by Sales")
ax.set_xlabel("Sales")
plt.tight_layout()
plt.savefig(OUT_DIR / "02_top_products.png", dpi=200)
plt.close()

# Chart 3: Category Sales vs Profit
fig, ax = plt.subplots(figsize=(8, 4.5))
x = np.arange(len(category_perf))
w = 0.38
ax.bar(x - w / 2, category_perf["Sales"], width=w, label="Sales")
ax.bar(x + w / 2, category_perf["Profit"], width=w, label="Profit")
ax.set_xticks(x)
ax.set_xticklabels(category_perf["Category"])
ax.set_title("Category Performance: Sales vs Profit")
ax.legend()
plt.tight_layout()
plt.savefig(OUT_DIR / "03_category_sales_profit.png", dpi=200)
plt.close()

# Chart 4: Regional Performance
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(region_perf["Region"], region_perf["Sales"], label="Sales")
ax.set_title("Regional Sales Performance")
ax.set_ylabel("Sales")
plt.tight_layout()
plt.savefig(OUT_DIR / "04_regional_performance.png", dpi=200)
plt.close()

# Print summary tables for report drafting
print("\n--- Category ---")
print(category_perf.to_string(index=False))
print("\n--- Region ---")
print(region_perf.to_string(index=False))
print("\n--- Biggest Loss Products ---")
print(loss_makers.to_string(index=False))