import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/sales_data.csv")

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Total Sales by Product
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nSales by Product:")
print(product_sales)

# Bar Chart
plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")
plt.close()

# Pie Chart
plt.figure(figsize=(6, 6))
product_sales.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Sales Distribution by Product")
plt.tight_layout()
plt.savefig("visualizations/pie_chart.png")
plt.close()

print("\nCharts saved successfully!")