
import config


def create_sql_prompt(question, context, conversation_history=None):

    history_text = ""

    if conversation_history:
        for message in conversation_history:
            role = message["role"].upper()
            content = message["content"]
            history_text += f"\n{role}: {content}\n"

    dialect = (
        "PostgreSQL"
        if config.DB_TYPE == "postgres"
        else "MySQL"
    )

    prompt = f"""
You are an expert {dialect} SQL query generator.

Your task is to convert the user's natural language
question into an accurate SQL query.

DATABASE TYPE:
{dialect}

DATABASE SCHEMA:
{context}

PREVIOUS CONVERSATION:
{history_text}

CURRENT USER QUESTION:
{question}

INSTRUCTIONS:

1. Understand the current question using conversation history.
2. Resolve follow-up references using previous messages.
3. Use only tables and columns available in the supplied schema.
4. Generate correct {dialect} syntax.
5. Never invent table names, columns or values.
6. Use correct JOIN relationships.
7. Generate the SQL statement requested by the user.
8. Do not add unnecessary joins or filters.
9. Return only the SQL query without explanations.
10. If the question is unclear, ask for clarification.

SQL QUERY:
"""

    return prompt
