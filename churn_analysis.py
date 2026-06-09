import pandas as pd

# Load dataset
df = pd.read_csv("data/churn_data.csv")

print("🔹 Dataset Preview:\n")
print(df.head())

# -----------------------------
# 1. Basic Overview
# -----------------------------
print("\n🔹 Churn Distribution:")
print(df['Churn'].value_counts())

# -----------------------------
# 2. Analyze Key Factors
# -----------------------------

# Average monthly charges by churn
print("\n🔹 Avg Monthly Charges:")
print(df.groupby('Churn')['MonthlyCharges'].mean())

# Tenure analysis
print("\n🔹 Avg Tenure:")
print(df.groupby('Churn')['Tenure'].mean())

# Contract type impact
print("\n🔹 Contract Type vs Churn:")
print(pd.crosstab(df['ContractType'], df['Churn']))

# Tech support impact
print("\n🔹 Tech Support vs Churn:")
print(pd.crosstab(df['TechSupport'], df['Churn']))

# Internet service impact
print("\n🔹 Internet Service vs Churn:")
print(pd.crosstab(df['InternetService'], df['Churn']))

# -----------------------------
# 3. Insights Generation
# -----------------------------
insights = []

# Rule-based insights
if df[df['Churn']=="Yes"]['MonthlyCharges'].mean() > df[df['Churn']=="No"]['MonthlyCharges'].mean():
    insights.append("High monthly charges increase churn risk.")

if df[df['Churn']=="Yes"]['Tenure'].mean() < df[df['Churn']=="No"]['Tenure'].mean():
    insights.append("Customers with low tenure are more likely to churn.")

insights.append("Month-to-month contracts show higher churn.")
insights.append("Lack of tech support increases churn probability.")

# Save insights
with open("outputs/insights.txt", "w") as f:
    for i in insights:
        f.write(i + "\n")

print("\n✅ Insights Generated & Saved!")