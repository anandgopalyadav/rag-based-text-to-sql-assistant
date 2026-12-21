
# RAG-Based Text-to-SQL Assistant

An AI-powered application that converts natural-language questions into SQL queries using Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs).

The application helps non-technical users interact with databases by describing the information they need in simple English instead of writing SQL queries manually.

## Project Overview

Many business users and reporting managers have access to databases but do not have sufficient SQL knowledge to retrieve information independently.

This project addresses that problem by providing an AI-powered assistant that:

- Understands questions written in natural language.
- Retrieves relevant database schema information using RAG.
- Generates SQL queries based on the database structure.
- Provides SQL explanations to help users understand the generated queries.
- Maintains conversation history for follow-up questions.

**Important:** The application generates SQL queries but does not execute them automatically. Users can review and run the queries themselves.

## Key Features

- Natural Language to SQL generation.
- Retrieval-Augmented Generation (RAG).
- Database schema extraction.
- Semantic search using ChromaDB.
- Local LLM integration using Ollama.
- OpenAI API integration option.
- SQL query validation.
- Conversation memory and persistent chat history.
- Streamlit-based interactive interface.
- SQL query explanations.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Ollama / OpenAI |
| RAG Framework | Custom Python implementation |
| Vector Database | ChromaDB |
| Embeddings | Sentence Transformers |
| Database | MySQL |
| SQL Validation | SQLGlot |
| Environment Management | Python dotenv |

## System Architecture

The following diagram explains how the application processes user questions and generates SQL queries.

### Architecture Diagram

![RAG-Based Text-to-SQL Assistant Architecture](docs/architecture.png)

### Architecture Flow (Mermaid)

```mermaid
flowchart TD
    A["User"] --> B["Streamlit UI"]
    B --> C["Natural Language Question"]

    C --> D["RAG Pipeline"]
    D --> E["Sentence Transformers"]
    E --> F["ChromaDB Vector Store"]
    F --> G["Relevant Database Schema"]

    G --> H["Context Builder"]
    C --> H

    H --> I["Prompt Template"]
    I --> J["LLM Layer"]

    J --> K["Ollama - Llama 3.1"]
    J -.-> L["OpenAI API - Optional"]

    K --> M["Generated SQL"]
    L --> M

    M --> N["SQL Validator"]
    N --> O["SQL Query and Explanation"]
    O --> P["Streamlit Response"]
    P --> Q["User Reviews and Copies SQL"]

    R["MySQL Database"] --> S["Schema Extractor"]
    S --> T["Schema Documents"]
    T --> F

    B <--> U["Conversation Memory"]
    B <--> V["Persistent Chat History"]
```

### How the Architecture Works

1. **User Input:** The user enters a question in natural language through the Streamlit interface.
2. **Question Embedding:** Sentence Transformers converts the question into a numerical embedding.
3. **Schema Retrieval:** ChromaDB searches for relevant database schema information.
4. **Context Building:** Relevant tables, columns, and relationships are added to the prompt.
5. **SQL Generation:** The LLM generates a SQL query using the retrieved database context.
6. **SQL Validation:** The generated query is checked for SQL syntax issues.
7. **Response:** The application displays the generated SQL query and its explanation.

### Schema Indexing Flow

1. The schema extractor connects to MySQL.
2. It reads database tables, columns, and relationships.
3. The extracted schema is converted into documents.
4. Sentence Transformers generates embeddings.
5. ChromaDB stores the embeddings for semantic retrieval.

## Project Structure

```text
Rag_text_to_sql/
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── schema_extractor.py
│   ├── query_executor.py
│   └── chat_history.py
│
├── llm/
│   ├── __init__.py
│   ├── prompt_template.py
│   └── sql_generator.py
│
├── rag/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── context_builder.py
│
├── validation/
│   ├── __init__.py
│   └── sql_validator.py
│
├── utils/
│   ├── __init__.py
│   ├── conversation_memory.py
│   └── query_explainer.py
│
└── docs/
    └── architecture.png
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/anandgopalyadav/rag-based-text-to-sql-assistant.git

cd rag-based-text-to-sql-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your database and LLM configuration:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=company_db

LLM_PROVIDER=ollama

OPENAI_API_KEY=
OPENAI_MODEL=gpt-4.1-mini

OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
```

Replace the database placeholders with your own MySQL credentials.

**Security Note:** Never upload your `.env` file or API keys to GitHub.

### 5. Install and Start Ollama

Download Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull llama3.1
```

Make sure Ollama is running before starting the application.

If you want to use OpenAI instead, configure a valid API key and set:

```env
LLM_PROVIDER=openai
```

Note that OpenAI API usage may incur separate charges.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Example Questions

Users can ask questions such as:

- Show all employees.
- List employees working in each department.
- Find employees earning more than 50,000.
- Show total sales by employee.
- Find completed sales transactions.
- Calculate total sales revenue by month.

The assistant generates SQL based on the available database schema.

## SQL Safety

- Generated SQL is not executed automatically.
- Users can review the query before running it.
- SQL validation checks the generated query for syntax issues.
- Database credentials should be stored in environment variables.
- Use appropriate database permissions and security controls.

## Current Limitations

- The current prototype is configured for MySQL.
- Local Ollama performance depends on available hardware.
- Database schema changes may require refreshing the schema and vector store.
- The application requires the configured database and LLM services to be accessible.

## Future Improvements

- Cloud deployment.
- Support for SQL Server and PostgreSQL.
- Improved SQL generation accuracy.
- Automatic database schema synchronization.
- User authentication and role-based access.
- Enhanced query explanation and error handling.

## Author

**Anand Gopal Yadav**

GitHub: [https://github.com/anandgopalyadav](https://github.com/anandgopalyadav)

Project Repository: [RAG-Based Text-to-SQL Assistant](https://github.com/anandgopalyadav/rag-based-text-to-sql-assistant)

---

*This project aims to make database access easier for non-technical users through natural language and AI-powered SQL generation.*
