import pandas as pd
import matplotlib.pyplot as plt
import os


try:
    df = pd.read_csv("sales_data.csv")
    print("Dataset loaded successfully.\n")
except FileNotFoundError:
    print("Error: sales_data.csv not found inside data folder.")
    exit()



# Remove duplicates
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.dropna(subset=['Date'])

# Ensure numeric columns
numeric_cols = ['Quantity', 'Price', 'Total_Sales']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df = df.dropna()



total_revenue = df['Total_Sales'].sum()
average_order_value = df['Total_Sales'].mean()

print("Total Revenue:", total_revenue)
print("Average Order Value:", round(average_order_value, 2))

# Sales by Product
sales_by_product = df.groupby('Product')['Total_Sales'].sum()

# Sales by Region
sales_by_region = df.groupby('Region')['Total_Sales'].sum()


if not os.path.exists("visualizations"):
    os.makedirs("visualizations")

# Chart 1: Bar Chart - Sales by Product
plt.figure()
sales_by_product.plot(kind='bar')
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.close()

# Chart 2: Pie Chart - Sales by Region
plt.figure()
sales_by_region.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Distribution by Region")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_by_region.png")
plt.close()

print("\nCharts saved successfully inside visualizations folder.")
