
from utils.conversation_memory import ConversationMemory

memory = ConversationMemory()

memory.add_message("user", "Show all employees.")

memory.add_message(
    "assistant",
    "SELECT * FROM employees;"
)

memory.add_message(
    "user",
    "Now show only IT employees."
)

print("Conversation History:")

for message in memory.get_history():
    print(message["role"], ":", message["content"])

print("\nRecent History:")
print(memory.get_recent_history())
