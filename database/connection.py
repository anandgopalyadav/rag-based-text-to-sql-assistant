
import config


def get_connection():
    """Connect to MySQL locally or PostgreSQL in the cloud."""

    try:
        if config.DB_TYPE == "mysql":
            import mysql.connector
            from mysql.connector import Error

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

        elif config.DB_TYPE == "postgres":
            import psycopg2
            from psycopg2.extras import RealDictCursor

            connection = psycopg2.connect(
                host=config.DB_HOST,
                port=config.DB_PORT,
                user=config.DB_USER,
                password=config.DB_PASSWORD,
                dbname=config.DB_NAME,
                sslmode=config.DB_SSLMODE,
                connect_timeout=15
            )

            print("PostgreSQL Database Connected Successfully!")

            return connection

    except Exception as e:
        print(f"Database Connection Error: {e}")
        return None
