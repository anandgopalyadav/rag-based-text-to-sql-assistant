
import os
from dotenv import load_dotenv

load_dotenv(override=True)


def get_setting(name, default=None):
    """Read from local environment or Streamlit Cloud Secrets."""
    value = os.getenv(name)

    if value is not None:
        return value

    try:
        import streamlit as st
        return st.secrets.get(name, default)
    except Exception:
        return default


# Database selection: mysql locally, postgres in Streamlit Cloud
DB_TYPE = str(get_setting("DB_TYPE", "mysql")).lower()

DB_HOST = get_setting("DB_HOST", "localhost")
DB_PORT = int(get_setting("DB_PORT", 3306))
DB_USER = get_setting("DB_USER")
DB_PASSWORD = get_setting("DB_PASSWORD")
DB_NAME = get_setting("DB_NAME", "company_db")
DB_SSLMODE = get_setting("DB_SSLMODE", "require")

# LLM selection
LLM_PROVIDER = str(get_setting("LLM_PROVIDER", "ollama")).lower()

GROQ_API_KEY = get_setting("GROQ_API_KEY")
GROQ_MODEL = get_setting(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

OPENAI_API_KEY = get_setting("OPENAI_API_KEY")
OPENAI_MODEL = get_setting(
    "OPENAI_MODEL",
    "gpt-4.1-mini"
)

OLLAMA_BASE_URL = get_setting(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)
OLLAMA_MODEL = get_setting("OLLAMA_MODEL", "llama3.1")


if DB_TYPE not in ["mysql", "postgres"]:
    raise ValueError("DB_TYPE must be 'mysql' or 'postgres'.")

if LLM_PROVIDER not in ["openai", "ollama", "groq"]:
    raise ValueError(
        "LLM_PROVIDER must be 'openai', 'ollama', or 'groq'."
    )
