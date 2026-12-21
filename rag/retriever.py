
from rag.embeddings import generate_embedding
from rag.vector_store import get_collection


def retrieve_documents(question, top_k=3):

    # Get ChromaDB collection
    collection = get_collection()

    # Convert user question into embedding
    query_embedding = generate_embedding(question)

    # Search relevant documents
    results = collection.query(

        query_embeddings=[query_embedding],

        n_results=min(top_k, collection.count()),

        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_documents = []

    # Extract search results
    for i in range(len(results["ids"][0])):

        retrieved_documents.append({

            "id": results["ids"][0][i],

            "document": results["documents"][0][i],

            "metadata": results["metadatas"][0][i],

            "distance": results["distances"][0][i]

        })

    return retrieved_documents
