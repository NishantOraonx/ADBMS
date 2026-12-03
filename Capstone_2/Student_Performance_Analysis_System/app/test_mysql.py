
import mysql.connector
from getpass import getpass

try:
    password = getpass("Enter your MySQL root password: ")

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="student_performance"
    )

    if connection.is_connected():
        print("MYSQL CONNECTION SUCCESSFUL!")

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM student")
        result = cursor.fetchone()

        print("Total students:", result[0])

        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        print("\nDatabase Tables:")
        for table in tables:
            print("-", table[0])

        cursor.close()
        connection.close()

except mysql.connector.Error as error:
    print("MYSQL CONNECTION ERROR:", error)
