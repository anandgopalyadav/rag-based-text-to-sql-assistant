
import mysql.connector
from mysql.connector import Error

import config


def get_connection():

    try:

        connection = mysql.connector.connect(

            host=config.DB_HOST,

            port=config.DB_PORT,

            user=config.DB_USER,

            password=config.DB_PASSWORD,

            database=config.DB_NAME

        )

        if connection.is_connected():

            print("MySQL Database Connected Successfully!")

        return connection

    except Error as e:

        print(f"Database Connection Error: {e}")

        return None
