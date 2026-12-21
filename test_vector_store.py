
import json

from rag.vector_store import (
    store_documents,
    get_collection
)


# Load schema documents

with open(
    "rag/schema_documents.json",
    "r",
    encoding="utf-8"
) as file:

    documents = json.load(file)


# Store documents

store_documents(documents)


# Verify stored documents

collection = get_collection()

print("\nCHROMADB VERIFICATION")

print("Total stored documents:", collection.count())

results = collection.get(
    include=["documents", "metadatas"]
)

for document_id, document, metadata in zip(
    results["ids"],
    results["documents"],
    results["metadatas"]
):

    print("\nDocument ID:", document_id)

    print("Metadata:", metadata)

    print("Content:", document[:150])


print("\nVector storage test completed!")
