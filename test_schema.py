from database.schema_extractor import extract_schema

schema = extract_schema()

if schema:

    print("\nDATABASE SCHEMA\n")

    for table, columns in schema.items():

        print(f"\nTable: {table}")

        for column in columns:

            print(
                f"Column: {column['column_name']} | "
                f"Type: {column['data_type']} | "
                f"Key: {column['column_key']}"
            )

else:

    print("Schema extraction failed.")