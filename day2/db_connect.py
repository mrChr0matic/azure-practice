import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="dbserverabishek.mysql.database.azure.com",
        user="abishek2004",
        password="P@shw0rd",
        database="PRACTICE",
        port=3306
    )
    if connection.is_connected():
        print("Connected to Azure MySQL database")
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        record = cursor.fetchone()
        print("You're connected to:", record[0])
except Error as e:
    print("Error while connecting to MySQL:", e)
finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed")
