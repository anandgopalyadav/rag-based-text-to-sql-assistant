
from database.connection import get_connection
import config


def execute_query(query, params=None):
    """
    Execute a SQL query using MySQL or PostgreSQL.

    Supports parameterized queries and returns dictionary rows.
    """

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        if config.DB_TYPE == "mysql":
            cursor = connection.cursor(dictionary=True)
        else:
            from psycopg2.extras import RealDictCursor
            cursor = connection.cursor(cursor_factory=RealDictCursor)

        cursor.execute(query, params or ())

        if cursor.description:
            rows = cursor.fetchall()
            return [dict(row) for row in rows]

        connection.commit()

        return {
            "success": True,
            "message": "Query executed successfully."
        }

    except Exception as e:
        connection.rollback()
        print("Query Execution Error:", e)
        return None

    finally:
        if cursor:
            cursor.close()

        connection.close()
