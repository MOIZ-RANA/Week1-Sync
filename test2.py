# You are given a CSV file titanic.csv.
# Task:
# Load the CSV using Pandas
# Show first 10 rows
# Select only these columns:

# Name
# Age
# Fare
# Handle missing values:
# Fill missing Age with mean age
# Rename columns:
# Name → Passenger_Name
# Fare → Ticket_Price
# Output:
# Final cleaned DataFrame should be ready for analysis.


import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
# print(df.head(10))
rf=df[["Name","Age","Fare"]]
# print(rf)
rf=rf.fillna(df["Age"].mean(), inplace=True)
# print(rf.head(30))
rf.rename(columns={"Name": "Passenger_name","Fare":"Ticket_Price"}, inplace=True)
print(rf.head(30))
