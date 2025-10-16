import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

#Load cleaned dataset 
data_path = os.path.join(os.getcwd(), "cleaned_data.csv")
df = pd.read_csv(data_path)
print("Cleaned data loaded successfully!")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

#Basic summary
print("\n--- Data Summary ---")
print(df.describe())
print("\n--- Missing Values ---")
print(df.isnull().sum())

#Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

#Add Month-Year column 
df['MonthYear'] = df['InvoiceDate'].dt.to_period('M')

#Monthly Revenue Trend 
monthly_sales = df.groupby('MonthYear')['TotalPrice'].sum()
plt.figure(figsize=(10,5))
monthly_sales.plot(marker='o', color='teal')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month-Year')
plt.ylabel('Total Revenue (£)')
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png")
plt.show()

#Top 10 Best-Selling Products
top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(x=top_products.values, y=top_products.index, palette="rocket")
plt.title('Top 10 Products by Quantity Sold')
plt.xlabel('Quantity Sold')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

#Top 10 Countries by Revenue
country_sales = df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=country_sales.values, y=country_sales.index, palette="viridis")
plt.title('Top 10 Countries by Revenue')
plt.xlabel('Revenue (£)')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig("top_countries.png")
plt.show()

#10 Customers by Spending 
top_customers = df.groupby('CustomerID')['TotalPrice'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_customers.values, y=top_customers.index, palette="cool")
plt.title('Top 10 Customers by Total Spending')
plt.xlabel('Total Spending (£)')
plt.ylabel('Customer ID')
plt.tight_layout()
plt.savefig("top_customers.png")
plt.show()

print("\n EDA completed successfully! Visualizations saved as PNG files.")
