import mysql.connector
from database import password, port, database

def init_db():
    try:
        # Connect without database first to ensure we can execute the CREATE DATABASE IF NOT EXISTS
        cnx = mysql.connector.connect(user="root", password=password, host="localhost", port=port)
        cursor = cnx.cursor()
        
        with open("database/newdb.sql", "r") as f:
            sql_file = f.read()
        
        # Split by semicolon to execute one by one
        # Note: This is a simple split and might fail if semicolons are inside strings.
        # However, for typical SQL dumps it usually works.
        commands = sql_file.split(';')
        
        for command in commands:
            cmd = command.strip()
            if cmd:
                try:
                    cursor.execute(cmd)
                except mysql.connector.Error as err:
                    print(f"Error executing command: {err}")
                    # Continue with other commands
        
        cnx.commit()
        print("Database initialized successfully.")
        cursor.close()
        cnx.close()
    except Exception as e:
        print(f"Failed to initialize database: {e}")

if __name__ == "__main__":
    init_db()
