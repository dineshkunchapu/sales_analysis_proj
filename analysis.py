import pandas as pd
import numpy as np

# Load CSV files
customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")

print("Data loaded successfully")
# Check missing values
print(customers.isnull().sum())
print(products.isnull().sum())
print(orders.isnull().sum())

# Remove duplicates if any
customers.drop_duplicates(inplace=True)
products.drop_duplicates(inplace=True)
orders.drop_duplicates(inplace=True)

# Convert date column
orders["order_date"] = pd.to_datetime(orders["order_date"])

print("Data cleaned successfully")

# Merge orders with customers
merged_df = pd.merge(orders, customers, on="customer_id")

# Merge with products
merged_df = pd.merge(merged_df, products, on="product_id")

print(merged_df.head())

# Calculate total sales
merged_df["total_sales"] = merged_df["quantity"] * merged_df["price"]

print(merged_df[["order_id", "total_sales"]])
revenue_by_product = merged_df.groupby("product_name")["total_sales"].sum()
print("\nRevenue by Product:\n", revenue_by_product)
revenue_by_customer = merged_df.groupby("customer_name")["total_sales"].sum().sort_values(ascending=False)
print("\nRevenue by Customer:\n", revenue_by_customer)
merged_df["month"] = merged_df["order_date"].dt.month

monthly_revenue = merged_df.groupby("month")["total_sales"].sum()
print("\nMonthly Revenue:\n", monthly_revenue)
mean_revenue = np.mean(monthly_revenue)
std_revenue = np.std(monthly_revenue)

print("\nMean Monthly Revenue:", mean_revenue)
print("Revenue Standard Deviation:", std_revenue)
