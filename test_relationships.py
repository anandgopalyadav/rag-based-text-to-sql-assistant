
from database.schema_extractor import extract_relationships

relationships = extract_relationships()

print("\nDATABASE RELATIONSHIPS\n")

if relationships:

    for relation in relationships:

        print(
            f"{relation['TABLE_NAME']}."
            f"{relation['COLUMN_NAME']} --> "
            f"{relation['REFERENCED_TABLE_NAME']}."
            f"{relation['REFERENCED_COLUMN_NAME']}"
        )

else:

    print("No relationships found.")
