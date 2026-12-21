
import re
import requests
import time
from openai import OpenAI

import config

from validation.sql_validator import validate_sql
from llm.prompt_template import create_sql_prompt
from rag.context_builder import build_context


def generate_with_ollama(prompt):
    url = f"{config.OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": config.OLLAMA_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"temperature": 0}
    }

    response = requests.post(url, json=payload, timeout=180)
    response.raise_for_status()

    return response.json()["message"]["content"]


def generate_with_openai(prompt):
    if not config.OPENAI_API_KEY:
        raise ValueError("OpenAI API key is missing.")

    client = OpenAI(api_key=config.OPENAI_API_KEY)

    response = client.responses.create(
        model=config.OPENAI_MODEL,
        input=prompt
    )

    return response.output_text


def generate_with_groq(prompt):
    """Generate SQL using Groq's OpenAI-compatible API."""

    if not config.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing.")

    client = OpenAI(
        api_key=config.GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    response = client.chat.completions.create(
        model=config.GROQ_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content or ""


def extract_sql(response):
    """Extract SQL from model output."""

    if not response or not response.strip():
        return None

    response = response.strip()

    keyword_pattern = (
        r"\b(?:SELECT|WITH|INSERT|UPDATE|DELETE|CREATE|ALTER|"
        r"DROP|TRUNCATE|REPLACE|RENAME|GRANT|REVOKE)\b"
    )

    # Check Markdown SQL code blocks.
    code_blocks = re.findall(
        r"```(?:sql)?\s*(.*?)```",
        response,
        flags=re.IGNORECASE | re.DOTALL
    )

    for block in code_blocks:
        candidate = block.strip()

        if re.match(keyword_pattern, candidate, re.IGNORECASE):
            return candidate

    # Check inline code.
    inline_blocks = re.findall(r"`([^`]+)`", response)

    for block in inline_blocks:
        candidate = block.strip()

        if re.match(keyword_pattern, candidate, re.IGNORECASE):
            return candidate

    # Check response starting directly with SQL.
    if re.match(keyword_pattern, response, re.IGNORECASE):
        return response

    # Check SQL after explanatory text.
    lines = response.splitlines()

    for index, line in enumerate(lines):
        if re.match(keyword_pattern, line.strip(), re.IGNORECASE):
            return "\n".join(lines[index:]).strip()

    return None


def generate_sql(
    question,
    provider=None,
    conversation_history=None,
    timings=None
):

    if provider is None:
        provider = config.LLM_PROVIDER

    provider = provider.lower()

    # Include conversation history in schema retrieval.
    retrieval_question = question

    if conversation_history:
        previous_context = "\n".join(
            message["content"]
            for message in conversation_history
        )

        retrieval_question = previous_context + "\n" + question

    # Retrieve relevant schema.
    retrieval_start = time.perf_counter()

    context = build_context(retrieval_question)

    if timings is not None:
        timings["rag_retrieval"] = (
            time.perf_counter() - retrieval_start
        )

    if not context:
        raise ValueError("No relevant database schema found.")

    # Build SQL prompt.
    prompt = create_sql_prompt(
        question,
        context,
        conversation_history
    )

    # Generate response using selected provider.
    generation_start = time.perf_counter()

    if provider == "ollama":
        generated_response = generate_with_ollama(prompt)

    elif provider == "openai":
        generated_response = generate_with_openai(prompt)

    elif provider == "groq":
        generated_response = generate_with_groq(prompt)

    else:
        raise ValueError("Unsupported LLM provider.")

    if timings is not None:
        timings["sql_generation"] = (
            time.perf_counter() - generation_start
        )

    # Extract SQL from response.
    cleaned_response = generated_response.strip()
    extracted_sql = extract_sql(cleaned_response)

    # Return clarification messages as normal text.
    if extracted_sql is None:
        return cleaned_response

    # Validate using configured database dialect.
    is_valid, message = validate_sql(extracted_sql)

    if not is_valid:
        raise ValueError(
            f"Generated SQL rejected: {message}"
        )

    return extracted_sql
