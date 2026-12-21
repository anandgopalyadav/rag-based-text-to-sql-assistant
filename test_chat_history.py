
from database.chat_history import (
    create_chat_tables,
    create_conversation,
    save_message,
    get_all_conversations,
    get_conversation_messages
)

# Create tables if they do not exist
create_chat_tables()

# Create a test conversation
chat_id = create_conversation(
    "Employee Database Questions"
)

# Save user message
save_message(
    conversation_id=chat_id,
    role="user",
    content="Show all employees."
)

# Save assistant response
save_message(
    conversation_id=chat_id,
    role="assistant",
    content="Here is your SQL query.",
    sql_query="SELECT * FROM employees;",
    explanation="This query retrieves all employee records."
)

# Retrieve conversations
print("\nAll Conversations:")

for chat in get_all_conversations():
    print(chat)

# Retrieve messages
print("\nConversation Messages:")

for message in get_conversation_messages(chat_id):
    print(message)
