
import json
from pathlib import Path


SCHEMA_PATH = Path("database/schema.json")


def load_schema():

    if not SCHEMA_PATH.exists():
        raise FileNotFoundError(
            "schema.json not found. "
            "Please run save_schema.py first."
        )

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = json.load(file)

    return schema


def create_table_documents(schema):

    documents = []

    tables = schema["tables"]
    relationships = schema["relationships"]

    for table_name, columns in tables.items():

        document = f"""
Database: {schema['database']}

Table: {table_name}

Columns:
"""

        for column in columns:

            document += (
                f"- {column['column_name']}: "
                f"{column['data_type']}"
            )

            if column["column_key"] == "PRI":
                document += " (Primary Key)"

            elif column["column_key"] == "MUL":
                document += " (Indexed / Foreign Key candidate)"

            document += "\n"

        document += "\nRelationships:\n"

        table_relationships = [
            relation for relation in relationships
            if relation["TABLE_NAME"] == table_name
            or relation["REFERENCED_TABLE_NAME"] == table_name
        ]

        if table_relationships:

            for relation in table_relationships:

                document += (
                    f"- {relation['TABLE_NAME']}."
                    f"{relation['COLUMN_NAME']} references "
                    f"{relation['REFERENCED_TABLE_NAME']}."
                    f"{relation['REFERENCED_COLUMN_NAME']}\n"
                )

        else:

            document += "- No foreign-key relationships found.\n"

        documents.append({

            "id": f"schema_{table_name}",

            "text": document.strip(),

            "metadata": {
                "database": schema["database"],
                "table": table_name,
                "document_type": "database_schema"
            }

        })

    return documents


def save_documents(documents):

    output_path = Path("rag/schema_documents.json")

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            documents,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"{len(documents)} schema documents saved successfully!")

    print(f"Location: {output_path}")
