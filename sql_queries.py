import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect('ecommerce.db')

queries = {
    " Total Sales by Country": """
        SELECT Country, SUM(TotalPrice) AS total_revenue
        FROM sales
        GROUP BY Country
        ORDER BY total_revenue DESC;
    """,

    " Total Customers by Country": """
        SELECT Country, COUNT(DISTINCT CustomerID) AS total_customers
        FROM sales
        GROUP BY Country
        ORDER BY total_customers DESC;
    """,

    " Monthly Revenue Growth": """
        SELECT strftime('%Y-%m', InvoiceDate) AS Month,
               SUM(TotalPrice) AS monthly_revenue
        FROM sales
        GROUP BY Month
        ORDER BY Month;
    """
}

for title, query in queries.items():
    print(f"\n{title}")
    df = pd.read_sql_query(query, conn)
    print(df.head())

conn.close()
