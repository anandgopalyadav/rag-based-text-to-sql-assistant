# RAG-Based Text-to-SQL Assistant

[![Live Demo](https://img.shields.io/badge/Live-Demo-brightgreen)](https://rag-based-text-to-sql-assistant-gpbelyl7nkyyrug87cgwrx.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.x-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/LLM-Groq-orange)](https://groq.com/)

An AI-powered application that converts natural-language questions into SQL queries using Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs).

The application helps non-technical users and reporting managers retrieve database information by describing what they need in simple English instead of writing SQL queries manually.

**Live Application:**  
https://rag-based-text-to-sql-assistant-gpbelyl7nkyyrug87cgwrx.streamlit.app/

---

## Project Overview

Many business users and reporting managers have access to databases but do not have sufficient SQL knowledge to retrieve information independently.

This project addresses that problem by providing an AI-powered assistant that:

- Understands questions written in natural language.
- Retrieves relevant database schema information using RAG.
- Generates SQL queries based on the database structure.
- Validates generated SQL syntax.
- Provides explanations to help users understand the generated queries.
- Maintains conversation history for follow-up questions.

**Important:** The application generates SQL queries but does not execute them automatically. Users can review, copy, and run the generated queries in their own database client.

## Live Demo

Try the application here:

**[Open RAG-Based Text-to-SQL Assistant](https://rag-based-text-to-sql-assistant-gpbelyl7nkyyrug87cgwrx.streamlit.app/)**

---

## Key Features

- Natural Language to SQL generation.
- Retrieval-Augmented Generation (RAG).
- Database schema extraction.
- Semantic search using ChromaDB.
- Sentence Transformers for text embeddings.
- Groq API integration for LLM-based SQL generation.
- Support for MySQL and PostgreSQL database configurations.
- SQL syntax validation using SQLGlot.
- Conversation memory and chat history.
- Streamlit-based interactive interface.
- SQL query explanations.
- Cloud deployment using Streamlit Community Cloud.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM Provider | Groq API |
| LLM Model | openai/gpt-oss-20b |
| RAG Implementation | Custom Python |
| Vector Database | ChromaDB |
| Embedding Model | Sentence Transformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Cloud Database | Aiven PostgreSQL |
| Local Database Support | MySQL |
| SQL Validation | SQLGlot |
| Chat History | SQLite |
| Deployment | Streamlit Community Cloud |
| Environment Management | Python dotenv |

---

## System Architecture

The application uses Retrieval-Augmented Generation to retrieve relevant database schema information before generating SQL queries.

### Architecture Diagram

![System Architecture](docs/system-architecture.png)

### Architecture Flow (Mermaid)

```mermaid
flowchart TD
    A["User"] --> B["Streamlit Cloud"]
    B --> C["Natural Language Question"]

    C --> D["Sentence Transformers"]
    D --> E["Question Embedding"]

    E --> F["ChromaDB Vector Store"]
    F --> G["Relevant Database Schema"]

    G --> H["Context Builder"]
    C --> H

    H --> I["Prompt Template"]
    I --> J["Groq API"]
    J --> K["Generated SQL"]

    K --> L["SQLGlot Validator"]
    L --> M["SQL Explanation"]
    M --> N["Streamlit Response"]

    N --> O["User Reviews and Copies SQL"]
    O --> P["User Runs SQL in Their Own Database Client"]

    Q["Aiven PostgreSQL"] --> R["Schema Extractor"]
    R --> S["Schema Documents"]
    S --> F

    B <--> T["Conversation Memory"]
    B <--> U["SQLite Chat History"]
```

### How the Architecture Works

1. **User Input:** The user enters a question in natural language through the Streamlit interface.
2. **Question Embedding:** Sentence Transformers converts the question into a numerical embedding.
3. **Schema Retrieval:** ChromaDB searches for relevant database schema information.
4. **Context Building:** Relevant tables, columns, and relationships are added to the prompt.
5. **SQL Generation:** The Groq API generates a SQL query using the retrieved database context.
6. **SQL Validation:** SQLGlot checks the generated query for SQL syntax issues.
7. **SQL Explanation:** The application generates an explanation of the SQL query.
8. **Final Response:** The application displays the generated SQL and its explanation. The user can copy and execute the query separately.

**Note:** The application does not automatically execute generated SQL against the database.

---

## Working Process

The following diagram explains the complete working process, from submitting a question to receiving the generated SQL query.

![Working Process](docs/working-process.png)

### Step-by-Step Working Process

**Step 1: User Question**

The user asks a question in simple English.

Example:

`Show employees earning more than 50000.`

**Step 2: Streamlit Interface**

The question is received through the Streamlit web application.

**Step 3: Schema Retrieval (RAG)**

Sentence Transformers converts the question into an embedding. ChromaDB searches for relevant database schema information, including tables and columns.

**Step 4: SQL Generation**

The retrieved schema and user question are combined into a prompt. The Groq API uses this context to generate the SQL query.

**Step 5: SQL Validation**

SQLGlot checks the generated SQL for syntax issues.

**Step 6: Query Explanation**

The application provides a simple explanation of the generated SQL query.

**Step 7: Final Response**

The application displays the SQL query and explanation. The user can copy the query and run it manually in their database client.

---

## Schema Indexing Process

The schema indexing process makes database structure available for semantic retrieval.

1. The schema extractor connects to the configured database.
2. It reads database tables, columns, and relationships.
3. The extracted schema is converted into documents.
4. Sentence Transformers generates embeddings for those documents.
5. ChromaDB stores the documents and embeddings.
6. When a user asks a question, the retriever searches for relevant schema information.

This helps the LLM generate SQL using the available database structure instead of relying only on general knowledge.

---

## Project Structure

The main project directory is organized into separate modules for database connectivity, LLM integration, RAG, validation, and utilities.

![Project Structure](docs/project-structure.png)

```text
rag-based-text-to-sql-assistant/
│
├── app.py
├── config.py
├── requirements.txt
├── save_schema.py
├── .gitignore
├── .env                         # Local configuration only
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── schema_extractor.py
│   ├── query_executor.py
│   ├── chat_history.py
│   └── schema.json
│
├── llm/
│   ├── __init__.py
│   ├── prompt_template.py
│   └── sql_generator.py
│
├── rag/
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── schema_documents.json
│
├── validation/
│   └── sql_validator.py
│
├── utils/
│   ├── conversation_memory.py
│   └── query_explainer.py
│
└── docs/
    ├── project-structure.png
    ├── system-architecture.png
    └── working-process.png
```

*Note: Runtime files and generated folders, such as the local ChromaDB storage directory, may also appear when the application runs.*

### Folder Responsibilities

| Folder/File | Responsibility |
|---|---|
| app.py | Main Streamlit application |
| config.py | Application and environment configuration |
| database/ | Database connection and schema extraction |
| llm/ | LLM prompts and SQL generation |
| rag/ | Embeddings, vector storage, and schema retrieval |
| validation/ | SQL syntax validation |
| utils/ | Conversation memory and query explanation |
| docs/ | Project diagrams and documentation |
| save_schema.py | Schema extraction and indexing utility |

---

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

Example configuration for the deployed PostgreSQL setup:

```env
DB_TYPE=postgres

DB_HOST=your_postgres_host
DB_PORT=your_postgres_port
DB_USER=your_postgres_user
DB_PASSWORD=your_postgres_password
DB_NAME=defaultdb
DB_SSLMODE=require

LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Replace the placeholders with your own database credentials and API key.

**For local MySQL configuration**, use:

```env
DB_TYPE=mysql

DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=company_db

LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

**Security Note:** Never upload your `.env` file, database password, or API keys to GitHub.

### 5. Extract and Index Database Schema

Run the schema indexing script:

```bash
python save_schema.py
```

This extracts the database schema, creates schema documents, generates embeddings, and stores them in ChromaDB.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## Cloud Deployment

The application is deployed using Streamlit Community Cloud.

### Deployment Architecture

| Service | Purpose |
|---|---|
| GitHub | Source code repository |
| Streamlit Community Cloud | Application hosting |
| Aiven PostgreSQL | Cloud database |
| Groq API | SQL generation and LLM tasks |
| ChromaDB | Vector storage and schema retrieval |
| Sentence Transformers | Text embeddings |

### Live Application

https://rag-based-text-to-sql-assistant-gpbelyl7nkyyrug87cgwrx.streamlit.app/

### Deployment Steps

1. Push the project code to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `app.py` as the application entry point.
4. Configure database credentials and API keys in Streamlit Secrets.
5. Deploy the application.

**Important:** Keep all sensitive credentials inside Streamlit Secrets or local environment variables. Never commit them to the repository.

---

## Example Questions

Users can ask questions such as:

- Show all employees.
- Find employees earning more than 50000.
- List employees working in each department.
- Show total sales by employee.
- Find completed sales transactions.
- Calculate total sales revenue by month.
- Show the number of employees in each department.
- Find departments with the highest average salary.

The assistant generates SQL based on the available database schema.

### Example

**User Question:**

```text
Show employees earning more than 50000.
```

**Generated SQL:**

```sql
SELECT *
FROM employees
WHERE salary > 50000;
```

The application also provides an explanation of the generated query.

---

## SQL Safety and Limitations

- Generated SQL is not executed automatically.
- Users can review and copy the query before running it.
- SQLGlot checks SQL syntax; this is not a complete security guarantee.
- Database credentials are stored in environment variables or deployment secrets.
- Use appropriate database permissions and security controls.
- Always review generated queries before executing them.

## Current Limitations

- SQL generation depends on the quality and completeness of the retrieved schema.
- Complex business logic may require additional context.
- Database schema changes may require refreshing the schema and vector store.
- The application requires the configured database and LLM services to be accessible.
- Local ChromaDB storage may need to be rebuilt if the deployment environment loses its local files.

## Future Improvements

- Support for additional database systems, including SQL Server.
- Improved SQL generation accuracy.
- Automatic database schema synchronization.
- Enhanced query explanation and error handling.
- User authentication and role-based access.
- Improved conversation context management.
- More advanced SQL validation and safety checks.

---

## Author

**Anand Gopal Yadav**

GitHub: [Anand Gopal Yadav](https://github.com/anandgopalyadav)

Project Repository: [RAG-Based Text-to-SQL Assistant](https://github.com/anandgopalyadav/rag-based-text-to-sql-assistant)

Live Application: [Try the Project](https://rag-based-text-to-sql-assistant-gpbelyl7nkyyrug87cgwrx.streamlit.app/)

---

*This project aims to make database access easier for non-technical users through natural language and AI-powered SQL generation.*