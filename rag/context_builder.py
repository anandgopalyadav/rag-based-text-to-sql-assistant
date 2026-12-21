
from rag.retriever import retrieve_documents


def build_context(question, top_k=3):

    documents = retrieve_documents(
        question,
        top_k=top_k
    )

    if not documents:
        return ""

    context = ""

    for index, result in enumerate(documents, start=1):

        context += f"""
DOCUMENT {index}

Table: {result['metadata']['table']}

Content:
{result['document']}

--------------------------------
"""

    return context


def build_rag_prompt(question):

    context = build_context(question)

    prompt = f"""
You are an expert SQL assistant.

Your task is to generate SQL queries
based on the user's question.

DATABASE CONTEXT:

{context}

USER QUESTION:

{question}

INSTRUCTIONS:

1. Use only the tables and columns provided.
2. Use correct table relationships.
3. Generate a valid SQL query.
4. Do not invent table names or columns.
5. Return only the SQL query.
"""

    return prompt
