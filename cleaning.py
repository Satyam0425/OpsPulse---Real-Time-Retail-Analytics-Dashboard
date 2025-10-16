import os
import pandas as pd

# 🧭 Step 1: Automatically detect the base directory
# (the folder where this script is saved)
base_dir = os.path.dirname(os.path.abspath(__file__))

# 🗂️ Step 2: Build the path to your dataset automatically
data_path = os.path.join(os.getcwd(), 'data.csv')

# 🧪 Step 3: Check if the file actually exists
if not os.path.exists(data_path):
    raise FileNotFoundError(f"❌ Dataset not found at: {data_path}")

print(f"✅ Loading dataset from: {data_path}")

# 🧹 Step 4: Load the dataset
df = pd.read_csv(data_path, encoding='unicode_escape')

# 🧼 Step 5: Basic cleaning
print("\nBefore cleaning:")
print(df.info())

# Drop duplicates
df.drop_duplicates(inplace=True)

# Drop rows with missing essential values
df.dropna(subset=['InvoiceNo', 'StockCode', 'Description', 'Quantity', 'InvoiceDate', 'UnitPrice'], inplace=True)

# Remove negative or zero quantities
df = df[df['Quantity'] > 0]

# Convert date columns
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

# Calculate total sales
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

print("\nAfter cleaning:")
print(df.info())

# 🧾 Step 6: Save cleaned data
data_path = os.path.join(os.getcwd(), "data.csv")
cleaned_path = os.path.join(os.getcwd(), "cleaned_data.csv")
df.to_csv(cleaned_path, index=False)
print(f"\n💾 Cleaned dataset saved at: {cleaned_path}")
