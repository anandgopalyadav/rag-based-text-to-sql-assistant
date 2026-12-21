
import json

from rag.embeddings import (
    generate_embedding,
    generate_embeddings
)


# Load our RAG documents

with open(
    "rag/schema_documents.json",
    "r",
    encoding="utf-8"
) as file:

    documents = json.load(file)


# Generate embedding for one document

sample_text = documents[0]["text"]

embedding = generate_embedding(sample_text)


print("\nSINGLE DOCUMENT EMBEDDING")

print("Vector dimensions:", len(embedding))

print("First 10 values:", embedding[:10])


# Generate embeddings for all documents

all_embeddings = generate_embeddings(documents)


print("\nALL DOCUMENT EMBEDDINGS")

print("Total documents:", len(all_embeddings))

print("Embedding dimensions:", len(all_embeddings[0]))


print("\nEmbedding generation successful!")
