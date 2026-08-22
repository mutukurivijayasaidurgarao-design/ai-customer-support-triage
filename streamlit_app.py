import streamlit as st
from app.support_agent import SupportAgent

# -----------------------------
# Configuration
# -----------------------------
st.set_page_config(
    page_title="Customer Support AI",
    page_icon="🤖",
    layout="centered"
)

# -----------------------------
# Initialize Agent
# -----------------------------
@st.cache_resource
def load_agent():
    return SupportAgent(
        "data/knowledge_base.json",
        confidence_threshold=0.25
    )

agent = load_agent()

# -----------------------------
# UI Header
# -----------------------------
st.title("🤖 Customer Support AI")
st.caption(
    "Tier-1 support assistant powered by retrieval and automated triage"
)

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# -----------------------------
# User Input & Processing
# -----------------------------
user_query = st.chat_input("Describe your issue...")

if user_query:

    # Display user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    with st.chat_message("user"):
        st.write(user_query)

    # Process query through our agent
    result = agent.handle_query(user_query)

    # -----------------------------
    # Build response
    # -----------------------------
    if result["status"] == "answered":

        response = result["answer"]

        with st.chat_message("assistant"):
            st.write(response)

            st.caption(
                f"Category: {result.get('category', 'unknown')} | "
                f"Confidence: {result.get('confidence', 0):.2f}"
            )

    else:

        response = (
            f"⚠️ **Escalating to a human support agent.**\n\n"
            f"**Reason:** {result.get('reason', 'The request requires human assistance.')}"
        )

        with st.chat_message("assistant"):
            st.markdown(response)

            st.caption(
                f"Category: {result.get('category', 'unknown')}"
            )

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )