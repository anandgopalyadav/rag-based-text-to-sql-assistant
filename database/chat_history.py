
import sqlite3
import os


# SQLite database location
DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "chat_history.db"
)


def get_chat_connection():

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def create_chat_tables():

    connection = get_chat_connection()

    cursor = connection.cursor()

    # Conversations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (

            conversation_id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Messages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (

            message_id INTEGER PRIMARY KEY AUTOINCREMENT,

            conversation_id INTEGER NOT NULL,

            role TEXT NOT NULL,

            content TEXT,

            sql_query TEXT,

            explanation TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (conversation_id)
                REFERENCES conversations(conversation_id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()

    connection.close()


def create_conversation(title="New Chat"):

    connection = get_chat_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO conversations (title) VALUES (?)",
        (title,)
    )

    conversation_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return conversation_id


def save_message(
    conversation_id,
    role,
    content=None,
    sql_query=None,
    explanation=None
):

    connection = get_chat_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO messages (
            conversation_id,
            role,
            content,
            sql_query,
            explanation
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        conversation_id,
        role,
        content,
        sql_query,
        explanation
    ))

    cursor.execute("""
        UPDATE conversations
        SET updated_at = CURRENT_TIMESTAMP
        WHERE conversation_id = ?
    """, (conversation_id,))

    connection.commit()
    connection.close()


def get_all_conversations():

    connection = get_chat_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM conversations
        ORDER BY updated_at DESC
    """)

    conversations = cursor.fetchall()

    connection.close()

    return [dict(row) for row in conversations]


def get_conversation_messages(conversation_id):

    connection = get_chat_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM messages
        WHERE conversation_id = ?
        ORDER BY message_id ASC
    """, (conversation_id,))

    messages = cursor.fetchall()

    connection.close()

    return [dict(row) for row in messages]


def delete_conversation(conversation_id):

    connection = get_chat_connection()
    cursor = connection.cursor()

    # Enable foreign key enforcement
    cursor.execute("PRAGMA foreign_keys = ON")

    cursor.execute("""
        DELETE FROM conversations
        WHERE conversation_id = ?
    """, (conversation_id,))

    connection.commit()
    connection.close()




if __name__ == "__main__":

    create_chat_tables()

    print("Chat history database created successfully!")
    print("Database location:", DB_PATH)
