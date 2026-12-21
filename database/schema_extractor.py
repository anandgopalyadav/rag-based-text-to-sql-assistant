
from database.connection import get_connection

import json

def extract_schema():

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:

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

        cursor.execute(query, ("company_db",))

        columns = cursor.fetchall()

        schema = {}

        for column in columns:

            table_name = column["TABLE_NAME"]

            if table_name not in schema:

                schema[table_name] = []

            schema[table_name].append({

                "column_name": column["COLUMN_NAME"],

                "data_type": column["DATA_TYPE"],

                "is_nullable": column["IS_NULLABLE"],

                "column_key": column["COLUMN_KEY"],

                "default": column["COLUMN_DEFAULT"]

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

        cursor.execute(query, ("company_db",))

        relationships = cursor.fetchall()

        return relationships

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

    complete_schema = {

        "database": "company_db",

        "tables": schema,

        "relationships": relationships

    }

    return complete_schema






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
