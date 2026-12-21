
import json

import config
from database.connection import get_connection


def extract_schema():
    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        if config.DB_TYPE == "mysql":
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    TABLE_NAME,
                    COLUMN_NAME,
                    DATA_TYPE,
                    IS_NULLABLE,
                    COLUMN_KEY,
                    COLUMN_DEFAULT
                FROM INFORMATION_SCHEMA.COLUMNS
                WHERE TABLE_SCHEMA = %s
                ORDER BY TABLE_NAME, ORDINAL_POSITION
            """

            cursor.execute(query, (config.DB_NAME,))

        else:
            from psycopg2.extras import RealDictCursor
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT
                    c.table_name,
                    c.column_name,
                    c.data_type,
                    c.is_nullable,
                    CASE
                        WHEN EXISTS (
                            SELECT 1
                            FROM information_schema.table_constraints tc
                            JOIN information_schema.key_column_usage kcu
                              ON tc.constraint_name = kcu.constraint_name
                             AND tc.table_schema = kcu.table_schema
                             AND tc.table_name = kcu.table_name
                            WHERE tc.constraint_type = 'PRIMARY KEY'
                              AND kcu.table_schema = c.table_schema
                              AND kcu.table_name = c.table_name
                              AND kcu.column_name = c.column_name
                        ) THEN 'PRI'
                        ELSE ''
                    END AS column_key,
                    c.column_default
                FROM information_schema.columns c
                WHERE c.table_schema = current_schema()
                ORDER BY c.table_name, c.ordinal_position
            """

            cursor.execute(query)

        columns = cursor.fetchall()
        schema = {}

        for column in columns:
            if config.DB_TYPE == "mysql":
                table_name = column["TABLE_NAME"]
                column_name = column["COLUMN_NAME"]
                data_type = column["DATA_TYPE"]
                is_nullable = column["IS_NULLABLE"]
                column_key = column["COLUMN_KEY"]
                default = column["COLUMN_DEFAULT"]
            else:
                table_name = column["table_name"]
                column_name = column["column_name"]
                data_type = column["data_type"]
                is_nullable = column["is_nullable"]
                column_key = column["column_key"]
                default = column["column_default"]

            if table_name not in schema:
                schema[table_name] = []

            schema[table_name].append({
                "column_name": column_name,
                "data_type": data_type,
                "is_nullable": is_nullable,
                "column_key": column_key,
                "default": default
            })

        return schema

    except Exception as e:
        print("Schema Extraction Error:", e)
        return None

    finally:
        if cursor:
            cursor.close()
        connection.close()


def extract_relationships():
    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        if config.DB_TYPE == "mysql":
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    TABLE_NAME,
                    COLUMN_NAME,
                    REFERENCED_TABLE_NAME,
                    REFERENCED_COLUMN_NAME,
                    CONSTRAINT_NAME
                FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
                WHERE TABLE_SCHEMA = %s
                  AND REFERENCED_TABLE_NAME IS NOT NULL
            """

            cursor.execute(query, (config.DB_NAME,))
            relationships = cursor.fetchall()

        else:
            from psycopg2.extras import RealDictCursor
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT
                    kcu.table_name AS table_name,
                    kcu.column_name AS column_name,
                    ccu.table_name AS referenced_table_name,
                    ccu.column_name AS referenced_column_name,
                    kcu.constraint_name AS constraint_name
                FROM information_schema.key_column_usage kcu
                JOIN information_schema.constraint_column_usage ccu
                  ON kcu.constraint_name = ccu.constraint_name
                 AND kcu.constraint_schema = ccu.constraint_schema
                JOIN information_schema.table_constraints tc
                  ON tc.constraint_name = kcu.constraint_name
                 AND tc.constraint_schema = kcu.constraint_schema
                WHERE tc.constraint_type = 'FOREIGN KEY'
                  AND kcu.table_schema = current_schema()
            """

            cursor.execute(query)
            relationships = cursor.fetchall()

        # Keep the same output format for both database types.
        if config.DB_TYPE == "mysql":
            return relationships

        return [
            {
                "TABLE_NAME": row["table_name"],
                "COLUMN_NAME": row["column_name"],
                "REFERENCED_TABLE_NAME": row["referenced_table_name"],
                "REFERENCED_COLUMN_NAME": row["referenced_column_name"],
                "CONSTRAINT_NAME": row["constraint_name"]
            }
            for row in relationships
        ]

    except Exception as e:
        print("Relationship Extraction Error:", e)
        return None

    finally:
        if cursor:
            cursor.close()
        connection.close()


def get_complete_schema():
    schema = extract_schema()
    relationships = extract_relationships()

    if schema is None or relationships is None:
        return None

    return {
        "database": config.DB_NAME,
        "tables": schema,
        "relationships": relationships
    }


def save_schema_to_json():
    complete_schema = get_complete_schema()

    if complete_schema is None:
        print("Schema extraction failed.")
        return

    with open(
        "database/schema.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            complete_schema,
            file,
            indent=4,
            default=str
        )

    print("Database schema saved successfully!")
