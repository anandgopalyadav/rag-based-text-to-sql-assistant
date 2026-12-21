
import requests
import time
import config

from openai import OpenAI


def create_explanation_prompt(user_question, query):

    return f"""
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


def explain_with_ollama(user_question, query):

    prompt = create_explanation_prompt(user_question, query)

    url = f"{config.OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": config.OLLAMA_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "options": {"temperature": 0}
    }

    response = requests.post(
        url,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


def explain_with_groq(user_question, query):

    prompt = create_explanation_prompt(user_question, query)

    client = OpenAI(
        api_key=config.GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    response = client.chat.completions.create(
        model=config.GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


def explain_with_openai(user_question, query):

    prompt = create_explanation_prompt(user_question, query)

    client = OpenAI(
        api_key=config.OPENAI_API_KEY
    )

    response = client.chat.completions.create(
        model=config.OPENAI_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()


def explain_sql_query(
    user_question,
    query,
    provider=None,
    timings=None
):

    if not user_question or not user_question.strip():
        raise ValueError("User question cannot be empty.")

    if not query or not query.strip():
        raise ValueError("SQL query cannot be empty.")

    if provider is None:
        provider = config.LLM_PROVIDER

    explanation_start = time.perf_counter()

    if provider == "ollama":

        explanation = explain_with_ollama(
            user_question,
            query
        )

    elif provider == "groq":

        explanation = explain_with_groq(
            user_question,
            query
        )

    elif provider == "openai":

        explanation = explain_with_openai(
            user_question,
            query
        )

    else:

        raise ValueError(
            f"Unsupported LLM provider: {provider}"
        )

    if timings is not None:

        timings["sql_explanation"] = (
            time.perf_counter() - explanation_start
        )

    return explanation
