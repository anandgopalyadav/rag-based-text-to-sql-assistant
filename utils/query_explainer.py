
import requests
import time
import config


def explain_with_ollama(user_question, query):
    prompt = f"""
    You are a helpful assistant explaining SQL queries to non-technical users.

    User's Question:
    {user_question}

    Generated SQL:
    {query}

    Explain in simple, everyday English:
    - What information does this query retrieve?
    - What condition or filter does it apply?

    Rules:
    1. Keep the explanation within 2-3 sentences.
    2. Use simple and natural language.
    3. Explain according to the user's original question.
    4. Do not provide headings, bullet points or lengthy descriptions.
    5. Do not make assumptions or add information not supported by the SQL.
    6. Avoid unnecessary technical terms.

    Give only the short explanation.
    """




    # prompt = f"""
    # You are an assistant explaining SQL queries to non-technical users.

    # ORIGINAL USER QUESTION:
    # {user_question}

    # GENERATED SQL QUERY:
    # {query}

    # Instructions:
    # 1. Explain the query in simple, natural English.
    # 2. Connect the explanation to what the user originally requested.
    # 3. Explain what information will be retrieved.
    # 4. Mention relevant tables, filters, joins or calculations.
    # 5. Do not invent information that is not present in the SQL.
    # 6. Do not assume salary periods, dates, or business meanings.
    # 7. If the SQL does not fully satisfy the user's request, mention it.

    # Keep the explanation concise and easy to understand.
    # """

    url = f"{config.OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": config.OLLAMA_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "options": {"temperature": 0}
    }

    response = requests.post(url, json=payload, timeout=180)
    response.raise_for_status()

    return response.json()["message"]["content"]


def explain_sql_query(user_question, query, provider=None, timings=None):

    if not user_question or not user_question.strip():
        raise ValueError("User question cannot be empty.")

    if not query or not query.strip():
        raise ValueError("SQL query cannot be empty.")

    if provider is None:
        provider = config.LLM_PROVIDER

    if provider == "ollama":
        explanation_start = time.perf_counter()
        explanation = explain_with_ollama(user_question, query)
        if timings is not None:
            timings['sql_explanation'] = time.perf_counter() - explanation_start
        return explanation

    else:
        raise ValueError("Currently, SQL explanation supports Ollama only.")





# import requests
import time
# import config


# def explain_with_ollama(query):
#     """
#     Explain an SQL query in simple English using Ollama.
#     """

#     prompt = f"""
#     You are an SQL expert who explains database queries
#     to non-technical users.

#     Explain the following SQL query in simple and clear English.

#     Your explanation should cover:
#     1. What information the query retrieves.
#     2. Which database tables are used.
#     3. What conditions or filters are applied.
#     4. Whether any JOIN, GROUP BY, or aggregation is used.

#     Avoid complicated technical language.

#     SQL Query:
#     {query}
#     """

#     url = f"{config.OLLAMA_BASE_URL}/api/chat"

#     payload = {
#         "model": config.OLLAMA_MODEL,
#         "messages": [
#             {"role": "user", "content": prompt}
#         ],
#         "stream": False,
#         "options": {"temperature": 0}
#     }

#     response = requests.post(url, json=payload, timeout=180)
#     response.raise_for_status()

#     return response.json()["message"]["content"]


# def explain_sql_query(query, provider=None):

#     if not query or not query.strip():
#         raise ValueError("SQL query cannot be empty.")

#     if provider is None:
#         provider = config.LLM_PROVIDER

#     if provider == "ollama":
#         return explain_with_ollama(query)

#     else:
#         raise ValueError("Currently, SQL explanation supports Ollama only.")
