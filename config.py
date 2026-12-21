
import os
from dotenv import load_dotenv

# Load local .env values.
# On Streamlit Cloud, values can come from st.secrets.
load_dotenv()


def get_setting(name, default=None):
    """Read a setting from environment variables or Streamlit secrets."""
    value = os.getenv(name)

    if value is not None:
        return value

    try:
        import streamlit as st
        return st.secrets.get(name, default)
    except Exception:
        return default


# Database Configuration
DB_HOST = get_setting("DB_HOST", "localhost")
DB_PORT = int(get_setting("DB_PORT", 3306))
DB_USER = get_setting("DB_USER")
DB_PASSWORD = get_setting("DB_PASSWORD")
DB_NAME = get_setting("DB_NAME")


# LLM Configuration
# Supported providers: ollama, openai, groq
LLM_PROVIDER = str(
    get_setting("LLM_PROVIDER", "ollama")
).lower()


# Groq Configuration
GROQ_API_KEY = get_setting("GROQ_API_KEY")

GROQ_MODEL = get_setting(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)


# OpenAI Configuration
OPENAI_API_KEY = get_setting("OPENAI_API_KEY")

OPENAI_MODEL = get_setting(
    "OPENAI_MODEL",
    "gpt-4.1-mini"
)


# Ollama Configuration
OLLAMA_BASE_URL = get_setting(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = get_setting(
    "OLLAMA_MODEL",
    "llama3.1"
)


# Validate LLM provider
if LLM_PROVIDER not in ["openai", "ollama", "groq"]:
    raise ValueError(
        "Invalid LLM_PROVIDER. Choose 'ollama', 'openai', or 'groq'."
    )
