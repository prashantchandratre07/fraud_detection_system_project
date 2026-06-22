import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="dbmanager",
    password="Prashant@28",
    database="fraud_detection",
    use_pure=True
)

cursor = conn.cursor()
