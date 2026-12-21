
import re
import requests
import time
from openai import OpenAI

import config

from validation.sql_validator import validate_sql
from llm.prompt_template import create_sql_prompt
from rag.context_builder import build_context


# Supported SQL command types
SQL_KEYWORDS = (
    "SELECT", "WITH", "INSERT", "UPDATE", "DELETE",
    "CREATE", "ALTER", "DROP", "TRUNCATE",
    "REPLACE", "RENAME", "GRANT", "REVOKE"
)


# --------------------------------
# OLLAMA
# --------------------------------

def generate_with_ollama(prompt):

    url = f"{config.OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": config.OLLAMA_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    response = requests.post(
        url,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]


# --------------------------------
# OPENAI
# --------------------------------

def generate_with_openai(prompt):

    if not config.OPENAI_API_KEY:
        raise ValueError(
            "OpenAI API key is missing."
        )

    client = OpenAI(
        api_key=config.OPENAI_API_KEY
    )

    response = client.responses.create(
        model=config.OPENAI_MODEL,
        input=prompt
    )

    return response.output_text


# --------------------------------
# GROQ
# --------------------------------

def generate_with_groq(prompt):

    if not config.GROQ_API_KEY:
        raise ValueError(
            "Groq API key is missing. "
            "Add GROQ_API_KEY to Streamlit Secrets or .env."
        )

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

    return response.choices[0].message.content or ""


# --------------------------------
# SQL EXTRACTION
# --------------------------------

def extract_sql(response):
    """
    Extract SQL from an LLM response.

    Supports:
    1. Raw SQL
    2. SQL inside Markdown code blocks
    3. SQL inside inline backticks
    4. SQL following explanatory text

    Returns None when no SQL command is found.
    """

    if not response or not response.strip():
        return None

    response = response.strip()

    keyword_pattern = (
        r"(?:SELECT|WITH|INSERT|UPDATE|DELETE|CREATE|ALTER|"
        r"DROP|TRUNCATE|REPLACE|RENAME|GRANT|REVOKE)\b"
    )

    # Case 1: SQL inside Markdown code blocks
    code_blocks = re.findall(
        r"```(?:sql)?\s*(.*?)```",
        response,
        flags=re.IGNORECASE | re.DOTALL
    )

    for block in code_blocks:

        candidate = block.strip()

        if re.match(keyword_pattern, candidate, re.IGNORECASE):
            return candidate

    # Case 2: SQL inside inline backticks
    inline_blocks = re.findall(
        r"`([^`]+)`",
        response
    )

    for block in inline_blocks:

        candidate = block.strip()

        if re.match(keyword_pattern, candidate, re.IGNORECASE):
            return candidate

    # Case 3: Response starts directly with SQL
    if re.match(keyword_pattern, response, re.IGNORECASE):
        return response

    # Case 4: SQL starts on a new line after explanation
    lines = response.splitlines()

    for index, line in enumerate(lines):

        if re.match(keyword_pattern, line.strip(), re.IGNORECASE):

            candidate = "\n".join(lines[index:]).strip()

            return candidate

    # No SQL found
    return None


# --------------------------------
# MAIN SQL GENERATOR
# --------------------------------

def generate_sql(
    question,
    provider=None,
    conversation_history=None,
    timings=None
):

    if provider is None:
        provider = config.LLM_PROVIDER

    provider = provider.lower()

    # Include conversation history in retrieval
    retrieval_question = question

    if conversation_history:

        previous_context = "\n".join(
            message["content"]
            for message in conversation_history
        )

        retrieval_question = previous_context + "\n" + question

    # Measure RAG retrieval time
    retrieval_start = time.perf_counter()

    context = build_context(retrieval_question)

    if timings is not None:
        timings["rag_retrieval"] = (
            time.perf_counter() - retrieval_start
        )

    if not context:
        raise ValueError(
            "No relevant database schema found."
        )

    # Create SQL prompt
    prompt = create_sql_prompt(
        question,
        context,
        conversation_history
    )

    # Measure LLM generation time
    generation_start = time.perf_counter()

    if provider == "ollama":

        generated_response = generate_with_ollama(prompt)

    elif provider == "openai":

        generated_response = generate_with_openai(prompt)

    elif provider == "groq":

        generated_response = generate_with_groq(prompt)

    else:

        raise ValueError(
            "Unsupported LLM provider. "
            "Choose 'ollama', 'openai', or 'groq'."
        )

    if timings is not None:
        timings["sql_generation"] = (
            time.perf_counter() - generation_start
        )

    # Extract SQL from response
    cleaned_response = generated_response.strip()

    extracted_sql = extract_sql(cleaned_response)

    # Return clarification or normal text
    if extracted_sql is None:
        return cleaned_response

    # Validate extracted SQL
    is_valid, message = validate_sql(extracted_sql)

    if not is_valid:
        raise ValueError(
            f"Generated SQL rejected: {message}"
        )

    # Return validated SQL
    return extracted_sql
