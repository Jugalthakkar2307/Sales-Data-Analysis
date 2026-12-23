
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

# Data cleaning
df = df.drop_duplicates()
df = df.dropna()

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
product_sales.to_csv(OUTPUT_DIR / "product_sales.csv")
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
print("Best-selling Product:", product_sales["Total_Quantity"].idxmax())
print("Highest Revenue Category:", category_sales.idxmax())
print("Highest Revenue City:", city_sales.idxmax())
print("Highest Revenue Month:", monthly_sales.idxmax())

print("\nAll reports and charts saved successfully!")
