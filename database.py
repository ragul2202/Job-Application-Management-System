import mysql.connector
from mysql.connector import Error


def get_connection():

    try:

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Ragul@2202",
            database="job_application_db"
        )

        return connection

    except Error as error:

        print("\nDatabase connection failed!")
        print("Error:", error)

        return None


if __name__ == "__main__":

    connection = get_connection()

    if connection:

        print("MySQL Connected Successfully!")

        connection.close()