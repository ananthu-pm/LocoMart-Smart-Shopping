
import mysql.connector
from database import password, port

def check_db(db_name):
    try:
        cnx = mysql.connector.connect(user="root", password=password, host="localhost", port=port, database=db_name)
        cursor = cnx.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"Tables in {db_name}: {[t[0] for t in tables]}")
        cursor.close()
        cnx.close()
    except mysql.connector.Error as err:
        print(f"Error checking {db_name}: {err}")

check_db("locomart_smart_shopping")
check_db("smart_shopping")
