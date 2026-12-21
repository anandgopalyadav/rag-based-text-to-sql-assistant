
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


# Database Configuration

DB_HOST = os.getenv("DB_HOST", "localhost")

DB_PORT = int(os.getenv("DB_PORT", 3306))

DB_USER = os.getenv("DB_USER")

DB_PASSWORD = os.getenv("DB_PASSWORD")

DB_NAME = os.getenv("DB_NAME")


# LLM Configuration

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4.1-mini"
)

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.1"
)


# Validate database configuration

if not all([DB_HOST, DB_USER, DB_PASSWORD, DB_NAME]):

    raise ValueError(
        "Database configuration is incomplete. "
        "Please check your .env file."
    )


if LLM_PROVIDER not in ["openai", "ollama"]:

    raise ValueError("Invalid LLM provider selected.")
