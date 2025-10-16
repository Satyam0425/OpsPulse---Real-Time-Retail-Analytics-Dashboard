import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

#Load cleaned data
df = pd.read_csv("cleaned_data.csv")
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

#Aggregate monthly revenue
df['MonthYear'] = df['InvoiceDate'].dt.to_period('M')
monthly_revenue = df.groupby('MonthYear')['TotalPrice'].sum().reset_index()
monthly_revenue['MonthYear'] = monthly_revenue['MonthYear'].astype(str)
monthly_revenue['MonthNumber'] = range(1, len(monthly_revenue)+1)  # For regression

#Linear Regression
X = monthly_revenue[['MonthNumber']]
y = monthly_revenue['TotalPrice']

model = LinearRegression()
model.fit(X, y)

#Predict next 3 months revenue
next_months = np.array([len(monthly_revenue)+1, len(monthly_revenue)+2, len(monthly_revenue)+3]).reshape(-1,1)
predictions = model.predict(next_months)

print("Predicted Revenue for next 3 months:")
for i, val in enumerate(predictions, 1):
    print(f"Month {len(monthly_revenue)+i}: {val:.2f}")

#Plot actual vs predicted revenue
plt.figure(figsize=(10,5))
plt.plot(monthly_revenue['MonthNumber'], monthly_revenue['TotalPrice'], marker='o', label='Actual Revenue')
plt.plot([len(monthly_revenue)+1, len(monthly_revenue)+2, len(monthly_revenue)+3], predictions, marker='x', linestyle='--', color='red', label='Predicted Revenue')
plt.xlabel("Month Number")
plt.ylabel("Revenue")
plt.title("Revenue Forecast (Simple Linear Regression)")
plt.legend()
plt.show()

#Export predictions to CSV 
pred_df = pd.DataFrame({
    'MonthNumber': [len(monthly_revenue)+1, len(monthly_revenue)+2, len(monthly_revenue)+3],
    'PredictedRevenue': predictions
})
pred_df.to_csv("predicted_revenue.csv", index=False)
print("✅ Predicted revenue exported to predicted_revenue.csv")
