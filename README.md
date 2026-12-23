
# Sales Data Analysis Project

A beginner-friendly data analytics project using Python, Pandas, and Matplotlib to clean, analyze, and visualize sales data. It generates business insights through product-wise, category-wise, city-wise, and monthly sales analysis.


## Technologies Used

- Python
- Pandas
- Matplotlib
- VS Code

## Project Features

- Load sales data using Pandas
- Check and clean missing and duplicate records
- Calculate total revenue
- Perform product-wise sales analysis
- Perform category-wise revenue analysis
- Perform city-wise sales analysis
- Analyze monthly sales revenue
- Create charts using Matplotlib
- Export cleaned data and analysis reports as CSV files
- Generate business insights from sales data

## Dataset Information

The project uses a sample sales dataset (`sales_data.csv`) containing 10 records and 7 columns.

The dataset includes:

- Order ID
- Date
- Product
- Category
- Price
- Quantity
- City

Note: The dataset contains sample records created for educational and demonstration purposes.

## Project Structure

Sales-Data-Analysis/
│
├── data/
│   └── sales_data.csv
│
├── notebooks/
│   └── sales_analysis.py
│
├── outputs/
│   ├── charts/
│   ├── cleaned_sales_data.csv
│   ├── product_sales.csv
│   ├── category_sales.csv
│   ├── city_sales.csv
│   └── monthly_sales.csv
│
├── requirements.txt
├── README.md
└── .gitignore

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Jugalthakkar2307/Sales-Data-Analysis.git
```

### 2. Open project folder

```bash
cd Sales-Data-Analysis
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python notebooks/sales_analysis.py
```

## Key Business Insights

- Total Orders: 10
- Total Revenue: Rs. 382000
- Total Quantity Sold: 35 units
- Best-selling Product by Quantity: Mouse
- Highest Revenue Product: Laptop
- Highest Revenue Category: Electronics
- Highest Revenue City: Ahmedabad
- Highest Revenue Month: April 2025

### Additional Findings

- Mouse represents 42.86% of total quantity sold but only 1.96% of total revenue.
- Laptop contributes approximately 62.83% of total revenue.
- Electronics contributes approximately 95.29% of total revenue.
- April's highest revenue came from a single order, so more data is needed to identify a consistent sales trend.


## Output

The project generates five CSV reports:

- Cleaned Sales Dataset
- Product Sales Report
- Category Sales Report
- City Sales Report
- Monthly Sales Report

It also generates five visualization charts:

1. Monthly Sales Revenue
2. Product-wise Sales Quantity
3. Category-wise Revenue
4. City-wise Revenue
5. Revenue Distribution by Category

All generated files are saved inside the `outputs/` folder.

## Author
JUGAL THAKKAR
