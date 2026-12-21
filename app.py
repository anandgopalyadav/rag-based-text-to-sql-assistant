import streamlit as st
import time
import config

from llm.sql_generator import generate_sql
from utils.query_explainer import explain_sql_query
from utils.conversation_memory import ConversationMemory

from database.schema_extractor import get_complete_schema
from rag.document_loader import create_table_documents, save_documents
from rag.vector_store import store_documents

from database.chat_history import (
    create_chat_tables,
    create_conversation,
    save_message,
    get_all_conversations,
    get_conversation_messages,
    delete_conversation
)


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==================================================
# 2. RAG INITIALIZATION
# ==================================================

@st.cache_resource
def initialize_rag():
    """Build the ChromaDB schema index for the configured database."""
    print("Initializing RAG database...")

    schema = get_complete_schema()

    if schema is None:
        raise RuntimeError(
            "Could not extract database schema. "
            "Check database settings and connectivity."
        )

    documents = create_table_documents(schema)

    if not documents:
        raise RuntimeError("No schema documents were generated.")

    save_documents(documents)
    store_documents(documents)

    print(f"RAG initialized with {len(documents)} schema documents.")

    return len(documents)


try:
    initialize_rag()

except Exception as e:
    st.error(f"RAG initialization failed: {e}")
    st.stop()


# ==================================================
# 3. DATABASE INITIALIZATION
# ==================================================

create_chat_tables()


# ==================================================
# 4. CUSTOM UI STYLING
# ==================================================

st.markdown("""
<style>

.stApp {
    background: #0b1020;
    color: #f1f5f9;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 5rem;
}

section[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263247;
}

h1 {
    font-size: 2.5rem !important;
    font-weight: 750 !important;
    color: #e2e8f0 !important;
}

[data-testid="stChatMessage"] {
    background: #151e30;
    border: 1px solid #263247;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 18px;
}

[data-testid="stCode"] {
    border: 1px solid #334155;
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stChatInput"] {
    border: 1px solid #475569;
    border-radius: 14px;
}

.stButton > button {
    background: #263449;
    color: white;
    border: 1px solid #475569;
    border-radius: 10px;
    min-height: 42px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #334b6b;
    border-color: #60a5fa;
    color: white;
}

hr {
    border-color: #263247;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 5. SESSION STATE INITIALIZATION
# ==================================================

if "active_conversation_id" not in st.session_state:
    st.session_state.active_conversation_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory()


# ==================================================
# 6. CONVERSATION MANAGEMENT FUNCTIONS
# ==================================================

def refresh_conversations():
    return get_all_conversations()


def save_user_message(question):

    conversation_id = st.session_state.active_conversation_id

    if conversation_id is None:

        conversation_id = create_conversation(
            question[:35]
        )

        st.session_state.active_conversation_id = conversation_id

    save_message(
        conversation_id=conversation_id,
        role="user",
        content=question
    )


def save_assistant_message(
    content,
    sql_query=None,
    explanation=None
):

    conversation_id = st.session_state.active_conversation_id

    save_message(
        conversation_id=conversation_id,
        role="assistant",
        content=content,
        sql_query=sql_query,
        explanation=explanation
    )


def load_conversation(conversation_id):

    rows = get_conversation_messages(conversation_id)

    messages = []
    memory = ConversationMemory()

    for row in rows:

        role = row["role"]

        if role == "user":

            content = row["content"] or ""

            messages.append({
                "role": "user",
                "content": content
            })

            memory.add_message("user", content)

        elif row["sql_query"]:

            sql_query = row["sql_query"]
            explanation = row["explanation"] or ""

            messages.append({
                "role": "assistant",
                "sql": sql_query,
                "explanation": explanation
            })

            memory.add_message(
                "assistant",
                f"Generated SQL:\n{sql_query}\nExplanation:\n{explanation}"
            )

        else:

            content = row["content"] or ""

            messages.append({
                "role": "assistant",
                "content": content
            })

            memory.add_message("assistant", content)

    st.session_state.active_conversation_id = conversation_id
    st.session_state.messages = messages
    st.session_state.memory = memory


def create_new_chat():

    st.session_state.active_conversation_id = None
    st.session_state.messages = []
    st.session_state.memory = ConversationMemory()


def clear_current_chat():

    conversation_id = st.session_state.active_conversation_id

    if conversation_id is not None:
        delete_conversation(conversation_id)

    create_new_chat()


def delete_chat(conversation_id):

    delete_conversation(conversation_id)

    if st.session_state.active_conversation_id == conversation_id:
        create_new_chat()


# ==================================================
# 7. SIDEBAR
# ==================================================

with st.sidebar:

    st.title("🤖 AI SQL Assistant")

    if st.button("+ New Chat", use_container_width=True):

        create_new_chat()
        st.rerun()

    st.divider()

    st.subheader("Chat History")

    conversations = refresh_conversations()

    if not conversations:

        st.caption("No previous conversations yet.")

    else:

        for chat in conversations:

            conversation_id = chat["conversation_id"]
            title = chat["title"]

            col1, col2 = st.columns([5, 1])

            with col1:

                if st.button(
                    title,
                    key=f"open_{conversation_id}",
                    use_container_width=True
                ):

                    load_conversation(conversation_id)
                    st.rerun()

            with col2:

                if st.button(
                    "🗑️",
                    key=f"delete_{conversation_id}"
                ):

                    delete_chat(conversation_id)
                    st.rerun()

    st.divider()

    st.subheader("Settings")

    st.write(f"LLM Provider: {config.LLM_PROVIDER.upper()}")

    if config.LLM_PROVIDER == "groq":
        st.write(f"Model: {config.GROQ_MODEL}")

    elif config.LLM_PROVIDER == "ollama":
        st.write(f"Model: {config.OLLAMA_MODEL}")

    elif config.LLM_PROVIDER == "openai":
        st.write(f"Model: {config.OPENAI_MODEL}")

    if st.button(
        "Clear Current Chat",
        use_container_width=True
    ):

        clear_current_chat()
        st.rerun()

    st.divider()

    st.caption("RAG-based Text-to-SQL Assistant")


# ==================================================
# 8. MAIN CHAT INTERFACE
# ==================================================

st.title("🤖 AI SQL Assistant")

st.caption(
    "Ask questions about your database in simple English."
)


# ==================================================
# 9. DISPLAY PREVIOUS MESSAGES
# ==================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "user":

            st.write(message["content"])

        else:

            if "content" in message:

                st.write(message["content"])

            elif "sql" in message:

                st.markdown("**Generated SQL Query**")

                st.code(
                    message["sql"],
                    language="sql"
                )

                st.markdown("**Explanation**")

                st.write(message["explanation"])


# ==================================================
# 10. USER INPUT
# ==================================================

question = st.chat_input(
    "Ask your database question..."
)


if question:

    normalized_question = question.lower().strip()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    save_user_message(question)


    # ==================================================
    # 11. HANDLE GREETINGS WITHOUT LLM
    # ==================================================

    greetings = {

        "hi": "Hello! How can I help you with your database?",

        "hello": "Hello! What would you like to know about your database?",

        "hey": "Hey! Ask me anything about your database.",

        "good morning": "Good morning! How can I help you?",

        "good afternoon": "Good afternoon! What database information do you need?",

        "good evening": "Good evening! How can I help you?"
    }

    if normalized_question in greetings:

        response = greetings[normalized_question]

        with st.chat_message("assistant"):
            st.write(response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.session_state.memory.add_message(
            "user", question
        )

        st.session_state.memory.add_message(
            "assistant", response
        )

        save_assistant_message(response)

        st.stop()


    # ==================================================
    # 12. HANDLE GOODBYE WITHOUT LLM
    # ==================================================

    goodbye_messages = {

        "bye": "Goodbye! Have a great day. Feel free to come back whenever you need help with your database.",

        "goodbye": "Goodbye! It was nice helping you.",

        "see you": "See you soon! Have a great day.",

        "see you later": "See you later! Have a great day.",

        "that's all": "Glad I could help! Goodbye.",

        "that is all": "Glad I could help! Goodbye.",

        "thank you, bye": "You're welcome! Goodbye.",

        "thanks, bye": "You're welcome! Goodbye."
    }

    ending_phrases = [

        "i want to end the conversation",

        "i want to end this conversation",

        "let's end the conversation",

        "lets end the conversation",

        "i have to go",

        "talk to you later",

        "i am leaving",

        "i need to go"
    ]

    goodbye_response = goodbye_messages.get(
        normalized_question
    )

    if goodbye_response is None:

        if any(
            phrase in normalized_question
            for phrase in ending_phrases
        ):

            goodbye_response = (
                "Understood! Goodbye. Have a great day."
            )

    if goodbye_response:

        with st.chat_message("assistant"):
            st.write(goodbye_response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": goodbye_response
        })

        st.session_state.memory.add_message(
            "user", question
        )

        st.session_state.memory.add_message(
            "assistant", goodbye_response
        )

        save_assistant_message(goodbye_response)

        st.stop()


    # ==================================================
    # 13. GENERATE SQL USING RAG + LLM
    # ==================================================

    try:

        total_start = time.perf_counter()
        performance_timings = {}

        with st.spinner("Understanding your question..."):

            history = st.session_state.memory.get_recent_history(
                limit=6
            )

            query = generate_sql(
                question,
                provider=config.LLM_PROVIDER,
                conversation_history=history,
                timings=performance_timings
            )


        # ==================================================
        # 14. HANDLE CLARIFICATION RESPONSES
        # ==================================================

        if not query.strip().upper().startswith(("SELECT", "WITH")):

            with st.chat_message("assistant"):

                st.write(query)

            st.session_state.memory.add_message(
                "user", question
            )

            st.session_state.memory.add_message(
                "assistant", query
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": query
            })

            save_assistant_message(query)

            total_elapsed = time.perf_counter() - total_start

            st.caption(
                f"Performance: RAG "
                f"{performance_timings.get('rag_retrieval', 0):.2f}s | "
                f"SQL generation "
                f"{performance_timings.get('sql_generation', 0):.2f}s | "
                f"Total {total_elapsed:.2f}s"
            )

            st.stop()


        # ==================================================
        # 15. EXPLAIN GENERATED SQL
        # ==================================================

        with st.spinner("Preparing explanation..."):

            explanation = explain_sql_query(
                user_question=question,
                query=query,
                provider=config.LLM_PROVIDER,
                timings=performance_timings
            )


        # ==================================================
        # 16. DISPLAY SQL AND EXPLANATION
        # ==================================================

        with st.chat_message("assistant"):

            st.markdown("**Generated SQL Query**")

            st.code(
                query,
                language="sql"
            )

            st.markdown("**Explanation**")

            st.write(explanation)

            total_elapsed = time.perf_counter() - total_start

            st.divider()

            st.caption("Performance metrics")

            metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

            metric_col1.metric(
                "RAG retrieval",
                f"{performance_timings.get('rag_retrieval', 0):.2f}s"
            )

            metric_col2.metric(
                "SQL generation",
                f"{performance_timings.get('sql_generation', 0):.2f}s"
            )

            metric_col3.metric(
                "SQL explanation",
                f"{performance_timings.get('sql_explanation', 0):.2f}s"
            )

            metric_col4.metric(
                "Total time",
                f"{total_elapsed:.2f}s"
            )


        # ==================================================
        # 17. SAVE ASSISTANT RESPONSE
        # ==================================================

        st.session_state.memory.add_message(
            "user",
            question
        )

        st.session_state.memory.add_message(
            "assistant",
            f"Generated SQL:\n{query}\nExplanation:\n{explanation}"
        )

        st.session_state.messages.append({

            "role": "assistant",

            "sql": query,

            "explanation": explanation
        })

        save_assistant_message(
            content=explanation,
            sql_query=query,
            explanation=explanation
        )


    except Exception as e:

        st.error(
            f"Something went wrong: {e}"
        )