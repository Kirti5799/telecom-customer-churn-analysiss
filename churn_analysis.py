import pandas as pd

# 1. Dataset load karein
df = pd.read_csv('telecom_churn.csv')

# 2. Basic data check aur missing values validation
print("Total Customers:", len(df))
print("Missing Values:\n", df.isnull().sum())

# 3. Overall Churn Rate (%) calculate karein
churn_rate = (df['Churn'] == 'Yes').mean() * 100
print(f"\nOverall Churn Rate: {churn_rate:.2f}%")

# 4. Contract Type ke hisab se Churn count
contract_churn = df.groupby(['Contract_Type', 'Churn']).size().unstack(fill_value=0)
print("\nChurn by Contract Type:\n", contract_churn)

# 5. Average Monthly Charges (Churned vs Retained Customers)
avg_charges = df.groupby('Churn')['Monthly_Charges'].mean()
print("\nAverage Monthly Charges by Churn Status:\n", avg_charges)

# 6. High-Risk Customers filter karein (Month-to-Month + No Tech Support)
high_risk = df[(df['Contract_Type'] == 'Month-to-Month') & (df['Tech_Support'] == 'No')]
print("\nHigh-Risk Customers Count:", len(high_risk))
s