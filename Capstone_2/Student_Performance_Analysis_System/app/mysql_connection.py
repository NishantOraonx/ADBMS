
import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

# Load .env from the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_mysql_connection():
    """Connect to the Student Performance MySQL database."""

    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database="student_performance"
    )


if __name__ == "__main__":
    try:
        connection = get_mysql_connection()

        if connection.is_connected():
            print("MySQL connection successful!")

            cursor = connection.cursor()
            cursor.execute("SHOW TABLES")

            print("\nAvailable tables:")
            for table in cursor.fetchall():
                print(table[0])

            cursor.close()
            connection.close()

    except mysql.connector.Error as error:
        print("MySQL connection failed:", error)
