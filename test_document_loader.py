
from rag.document_loader import (
    load_schema,
    create_table_documents,
    save_documents
)


# Load database schema
schema = load_schema()


# Convert schema into text documents
documents = create_table_documents(schema)


# Display generated documents
for document in documents:

    print("\n" + "=" * 60)

    print("DOCUMENT ID:", document["id"])

    print(document["text"])

    print("METADATA:", document["metadata"])


# Save documents
save_documents(documents)
