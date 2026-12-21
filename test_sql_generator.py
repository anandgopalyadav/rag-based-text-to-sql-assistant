
from llm.sql_generator import generate_sql
from utils.query_explainer import explain_sql_query
from utils.conversation_memory import ConversationMemory

# Create conversation memory
memory = ConversationMemory()

print("=" * 60)
print("                 AI SQL ASSISTANT")
print("=" * 60)
print("Ask your database questions in simple English.")
print("Commands: 'clear' to reset conversation, 'exit' to close.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() in ["exit", "quit", "bye"]:
        print("AI Assistant: Goodbye!")
        break

    if question.lower() == "clear":
        memory.clear_history()
        print("AI Assistant: Conversation history cleared.")
        continue

    if not question:
        print("AI Assistant: Please enter a question.")
        continue

    try:
        print("\nAI Assistant: Generating SQL...")

        # Get previous conversation before storing current question
        history = memory.get_recent_history(limit=6)

        # Generate SQL using conversation history
        query = generate_sql(
            question,
            provider="ollama",
            conversation_history=history
        )

        print("\nGenerated SQL Query:")
        print("-" * 50)
        print(query)
        print("-" * 50)

        # Explain SQL based on original question
        explanation = explain_sql_query(
            user_question=question,
            query=query,
            provider="ollama"
        )

        print("\nExplanation:")
        print(explanation)

        # Save current interaction in memory
        memory.add_message("user", question)

        memory.add_message(
            "assistant",
            f"Generated SQL:\n{query}\nExplanation:\n{explanation}"
        )

    except Exception as e:
        print("\nAI Assistant: Something went wrong.")
        print("Error:", e)









# from llm.sql_generator import generate_sql
# from utils.query_explainer import explain_sql_query

# print("=" * 60)
# print("             AI SQL ASSISTANT")
# print("=" * 60)
# print("Ask your database questions in simple English.")
# print("Type 'exit' to close the chatbot.")

# while True:

#     question = input("\nYou: ").strip()

#     if question.lower() in ["exit", "quit", "bye"]:
#         print("AI Assistant: Goodbye!")
#         break

#     if not question:
#         print("AI Assistant: Please enter a question.")
#         continue

#     try:
#         print("\nAI Assistant: Generating SQL...")

#         # Generate SQL from user input
#         query = generate_sql(question, provider="ollama")

#         print("\nGenerated SQL Query:")
#         print("-" * 50)
#         print(query)
#         print("-" * 50)

#         # Explain SQL using original user question
#         print("\nAI Assistant: Explaining your query...")

#         explanation = explain_sql_query(
#             user_question=question,
#             query=query,
#             provider="ollama"
#         )

#         print("\nExplanation:")
#         print(explanation)

#     except Exception as e:
#         print("\nAI Assistant: Something went wrong.")
#         print("Error:", e)






# from llm.sql_generator import generate_sql


# print("=" * 60)
# print("       AI SQL ASSISTANT")
# print("=" * 60)

# print("Ask your database questions in simple English.")
# print("Type 'exit' to close the chatbot.")

# while True:

#     print("\n")

#     question = input("You: ").strip()

#     # Exit condition
#     if question.lower() in ["exit", "quit", "bye"]:
#         print("AI Assistant: Goodbye! Have a great day!")
#         break

#     # Handle empty input
#     if not question:
#         print("AI Assistant: Please enter a question.")
#         continue

#     try:

#         print("\nAI Assistant: Generating SQL...\n")

#         query = generate_sql(
#             question,
#             provider="ollama"
#         )

#         print("Generated SQL Query:")
#         print("-" * 50)
#         print(query)
#         print("-" * 50)

#     except Exception as e:

#         print("AI Assistant: Something went wrong.")
#         print("Error:", e)




