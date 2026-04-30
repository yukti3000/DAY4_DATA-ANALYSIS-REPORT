import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")

df.columns = df.columns.str.strip().str.lower()

print("Columns:", df.columns.tolist())
print("\nMissing Values:\n", df.isnull().sum())

df["age"] = pd.to_numeric(df["age"], errors='coerce')
df["salary"] = pd.to_numeric(df["salary"], errors='coerce')

df = df.dropna(subset=["age", "salary", "city"])

# AGGREGATION (PIVOT) ---
pivot = df.pivot_table(index="city", values="salary", aggfunc="mean")
print("\nAverage Salary by City:\n", pivot)

#VISUAL STORYTELLING---
plt.figure(figsize=(12,5))

# Histogram
plt.subplot(1,2,1)
sns.histplot(df["salary"], bins=5)
plt.title("Salary Distribution")

# Bar Plot
plt.subplot(1,2,2)
sns.barplot(x="city", y="salary", data=df)
plt.title("Salary by City")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Box Plot
plt.figure(figsize=(8,5))
sns.boxplot(x="city", y="salary", data=df)
plt.title("Salary Outliers by City")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(6,5))
sns.heatmap(df[["age","salary"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()