
from database.schema_extractor import save_schema_to_json
from rag.document_loader import load_schema, create_table_documents, save_documents
from rag.vector_store import store_documents


def main():
    print("Starting schema extraction...")

    # Step 1: Extract schema from the configured database
    save_schema_to_json()

    # Step 2: Load extracted schema
    schema = load_schema()

    # Step 3: Convert schema into documents
    documents = create_table_documents(schema)

    # Step 4: Save documents as JSON
    save_documents(documents)

    # Step 5: Generate embeddings and store in ChromaDB
    store_documents(documents)

    print("\nSchema indexing completed successfully!")


if __name__ == "__main__":
    main()
