
import json

from database.schema_extractor import get_complete_schema


complete_schema = get_complete_schema()


if complete_schema:

    print("\nCOMPLETE DATABASE SCHEMA\n")

    print(
        json.dumps(
            complete_schema,
            indent=4,
            default=str
        )
    )

else:

    print("Unable to extract complete schema.")
