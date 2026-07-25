import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Luxury_Housing_Cleaned.csv")

print(df.describe())

print("\nTop 10 Micro Markets")
print(df["Micro_Market"].value_counts().head(10))

print("\nTop Developers")
print(df["Developer_Name"].value_counts().head(10))

print("\nConfiguration")
print(df["Configuration"].value_counts())

print("\nSales Channel")
print(df["Sales_Channel"].value_counts())

print("\nBuyer Type")
print(df["Buyer_Type"].value_counts())

plt.figure(figsize=(10,5))
df["Micro_Market"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Micro Markets")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
df["Configuration"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Configuration Distribution")
plt.show()