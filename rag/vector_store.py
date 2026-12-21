
import chromadb

from rag.embeddings import generate_embeddings


# Create persistent ChromaDB client

client = chromadb.PersistentClient(
    path="./chroma_db"
)


# Create or access collection

collection = client.get_or_create_collection(
    name="database_schema",
    metadata={"hnsw:space": "cosine"}
)


def store_documents(documents):

    if not documents:
        print("No documents available.")
        return

    # Generate embeddings
    embeddings = generate_embeddings(documents)

    # Extract document information
    ids = [
        document["id"]
        for document in documents
    ]

    texts = [
        document["text"]
        for document in documents
    ]

    metadatas = [
        document["metadata"]
        for document in documents
    ]

    # Store documents in ChromaDB
    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(
        f"{len(documents)} documents stored "
        "successfully in ChromaDB!"
    )


def get_collection():
    return collection
