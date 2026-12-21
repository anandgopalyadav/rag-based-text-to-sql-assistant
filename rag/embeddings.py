
import os

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(
    MODEL_NAME,
    local_files_only=True
)


def generate_embedding(text):

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()


def generate_embeddings(documents):

    texts = [
        document["text"]
        for document in documents
    ]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings.tolist()






# from sentence_transformers import SentenceTransformer


# # Load the embedding model
# MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# model = SentenceTransformer(MODEL_NAME)


# def generate_embedding(text):

#     """
#     Convert text into a numerical vector.
#     """

#     embedding = model.encode(
#         text,
#         normalize_embeddings=True
#     )

#     return embedding.tolist()


# def generate_embeddings(documents):

#     """
#     Generate embeddings for multiple documents.
#     """

#     texts = [
#         document["text"]
#         for document in documents
#     ]

#     embeddings = model.encode(
#         texts,
#         normalize_embeddings=True
#     )

#     return embeddings.tolist()
