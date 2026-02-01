
import mysql.connector
from database import password, database, port

try:
    cnx = mysql.connector.connect(user="root", password=password, host="localhost", port=port)
    print("Connected to MySQL server")
    
    cursor = cnx.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
    print(f"Database {database} ensured")
    
    cnx.database = database
    print(f"Connected to database {database}")
    
    cursor.close()
    cnx.close()
except Exception as e:
    print(f"Error: {e}")
