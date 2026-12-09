import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Load database settings from the .env file
load_dotenv()


# FUNCTION 1: DATABASE CONNECTION

def get_connection():

    try:

        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "inventory_user"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "inventory_db")
        )

        if connection.is_connected():
            return connection

    except Error as e:

        print("Database Connection Error:", e)

    return None
