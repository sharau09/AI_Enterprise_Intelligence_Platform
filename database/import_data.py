import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sharau@09",   # Replace with your MySQL password
    database="EnterpriseDB"
)

cursor = conn.cursor()
 
# Load CSV
customers = pd.read_csv("data/cleaned/customers_clean.csv")

# Insert rows
for _, row in customers.iterrows():
    cursor.execute("""
        INSERT INTO Customers
        (CustomerID, CustomerName, Gender, Age, City, State, JoinDate)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        row["CustomerID"],
        row["CustomerName"],
        row["Gender"],
        int(row["Age"]),
        row["City"],
        row["State"],
        row["JoinDate"]
    ))

conn.commit()

print("Customers Imported Successfully!")

cursor.close()
conn.close()