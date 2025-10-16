import sqlite3
import pandas as pd

# Connect or create DB
conn = sqlite3.connect('ecommerce.db')
cursor = conn.cursor()

# Load cleaned CSV
df = pd.read_csv('cleaned_data.csv')

# Save to SQL table
df.to_sql('sales', conn, if_exists='replace', index=False)
print("Data loaded into SQLite!")
