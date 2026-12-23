
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = OUTPUT_DIR / "charts"

OUTPUT_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

print("\n========== SALES DATA ANALYSIS ==========")

print("\nFirst 5 Records:")
print(df.head())


# Data quality checks

print("\n========== DATA QUALITY CHECK ==========")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Count duplicate records
duplicate_count = df.duplicated().sum()
print("\nDuplicate Records:", duplicate_count)

# Store original number of rows
original_rows = len(df)

# Remove duplicate records
df = df.drop_duplicates()

# Remove records with missing values
df = df.dropna()

# Display cleaning results
print("\n========== CLEANING SUMMARY ==========")
print("Original Rows:", original_rows)
print("Remaining Rows:", len(df))
print("Rows Removed:", original_rows - len(df))


df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Price"] * df["Quantity"]
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# General analysis
total_orders = df["OrderID"].nunique()
total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()

print("\nTotal Orders:", total_orders)
print("Total Revenue: Rs.", total_revenue)
print("Total Quantity Sold:", total_quantity)

# Product analysis
product_sales = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
).sort_values("Total_Quantity", ascending=False)

print("\nProduct-wise Sales:")
print(product_sales)

# Category analysis
category_sales = df.groupby("Category")["Revenue"].sum()

print("\nCategory-wise Revenue:")
print(category_sales)

# City analysis
city_sales = df.groupby("City")["Revenue"].sum()

print("\nCity-wise Revenue:")
print(city_sales)

# Monthly analysis
monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)

# Save analysis results
df.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)

category_sales.to_csv(OUTPUT_DIR / "category_sales.csv")
city_sales.to_csv(OUTPUT_DIR / "city_sales.csv")
monthly_sales.to_csv(OUTPUT_DIR / "monthly_sales.csv")

# Chart 1: Monthly sales
plt.figure(figsize=(9, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.grid()
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_sales.png")
plt.close()

# Chart 2: Product sales
plt.figure(figsize=(9, 5))
product_sales["Total_Quantity"].plot(kind="bar")
plt.title("Product-wise Sales Quantity")
plt.xlabel("Product")
plt.ylabel("Quantity")
plt.tight_layout()
plt.savefig(CHART_DIR / "product_sales.png")
plt.close()

# Chart 3: Category revenue
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig(CHART_DIR / "category_sales.png")
plt.close()

# Chart 4: City revenue
plt.figure(figsize=(8, 5))
city_sales.plot(kind="bar")
plt.title("City-wise Revenue")
plt.xlabel("City")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig(CHART_DIR / "city_sales.png")
plt.close()

# Chart 5: Category distribution
plt.figure(figsize=(7, 7))
category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Revenue Distribution by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig(CHART_DIR / "category_distribution.png")
plt.close()


# Business insights
print("\n========== BUSINESS INSIGHTS ==========")

# 1. Best-selling product by quantity
best_selling_product = product_sales["Total_Quantity"].idxmax()

print("\nBest-selling Product:", best_selling_product)

# 2. Product revenue contribution
product_sales["Revenue_Share_%"] = (
    product_sales["Total_Revenue"] / total_revenue * 100
).round(2)

product_sales["Quantity_Share_%"] = (
    product_sales["Total_Quantity"] / total_quantity * 100
).round(2)
# Save updated product sales report
product_sales.to_csv(OUTPUT_DIR / "product_sales.csv")

print("\nProduct Revenue Contribution:")
print(product_sales)

# 3. Mouse analysis
mouse_quantity = product_sales.loc["Mouse", "Total_Quantity"]
mouse_revenue = product_sales.loc["Mouse", "Total_Revenue"]

print("\nMouse Analysis:")
print("Units Sold:", mouse_quantity)
print("Quantity Share:", round(mouse_quantity / total_quantity * 100, 2), "%")
print("Revenue:", mouse_revenue)
print("Revenue Share:", round(mouse_revenue / total_revenue * 100, 2), "%")

# 4. Laptop analysis
laptop_revenue = product_sales.loc["Laptop", "Total_Revenue"]

print("\nLaptop Revenue Share:",
      round(laptop_revenue / total_revenue * 100, 2), "%")

# 5. Category revenue contribution
print("\nCategory Revenue Contribution:")

for category, revenue in category_sales.items():
    percentage = (revenue / total_revenue) * 100
    print(category, ":", round(percentage, 2), "%")

# 6. City analysis
print("\nHighest Revenue City:", city_sales.idxmax())

# 7. Monthly analysis
best_month = monthly_sales.idxmax()

print("\nHighest Revenue Month:", best_month)
print("Revenue:", monthly_sales.max())

# Check number of orders in April
april_orders = df.loc[
    df["Month"] == "2025-04", "OrderID"
].nunique()

print("\nApril 2025 Orders:", april_orders)

if april_orders == 1:
    print("Note: April revenue came from one order.")
    print("More data is needed to identify a consistent sales trend.")

print("\nAnalysis completed successfully!")


print("\nAll reports and charts saved successfully!")
