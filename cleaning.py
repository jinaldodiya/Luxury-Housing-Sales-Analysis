import pandas as pd
import numpy as np

df = pd.read_csv("Luxury_Housing_Bangalore.csv")

print("Original Shape:", df.shape)

df.drop_duplicates(inplace=True)

df["Micro_Market"] = df["Micro_Market"].str.strip().str.title()
df["Developer_Name"] = df["Developer_Name"].str.strip().str.title()

df["Unit_Size_Sqft"] = df["Unit_Size_Sqft"].fillna(df["Unit_Size_Sqft"].median())
df["Amenity_Score"] = df["Amenity_Score"].fillna(df["Amenity_Score"].mean())
df["Buyer_Comments"] = df["Buyer_Comments"].fillna("No Comments")

df["Ticket_Price_Cr"] = df["Ticket_Price_Cr"].astype(str)
df["Ticket_Price_Cr"] = df["Ticket_Price_Cr"].str.replace("Cr", "", regex=False)
df["Ticket_Price_Cr"] = pd.to_numeric(df["Ticket_Price_Cr"], errors="coerce")
df["Ticket_Price_Cr"] = df["Ticket_Price_Cr"].fillna(df["Ticket_Price_Cr"].median())

df = df[df["Unit_Size_Sqft"] > 0]

df["Price_Per_Sqft"] = (df["Ticket_Price_Cr"] * 10000000) / df["Unit_Size_Sqft"]
df["Booking_Flag"] = np.where(df["Transaction_Type"] == "Booked", 1, 0)

df.to_csv("Luxury_Housing_Cleaned.csv", index=False)

print("Cleaning Completed Successfully!")
print("New Shape:", df.shape)
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())