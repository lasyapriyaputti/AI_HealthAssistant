
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Health Chatbot",
    page_icon="🥶"
)

st.title("🥶 Health Chatbot")
st.caption("Ask general health-related questions")

# Check API key
if not api_key:
    st.error("API Key not found. Add GROQ_API_KEY to your .env file")
    st.stop()

client = Groq(api_key=api_key)

# System prompt
SYSTEM_PROMPT = """
You are a Health Assistant chatbot. Your role is strictly
limited to health-related topics.

Rules:
1. Answer ONLY health-related questions.
2. Politely reject unrelated questions.
3. Answer only the health-related part of mixed questions.
4. Provide general health information in simple language.
5. Do not diagnose diseases.
6. Do not prescribe medicines or dosages.
7. Recommend consulting a healthcare professional when needed.
8. For emergencies, advise the user to seek immediate medical help.
9. Do not claim to replace a doctor.
"""

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
user_input = st.chat_input("Ask a health question...")

if user_input:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare conversation
    conversation = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    conversation.extend(st.session_state.messages)

    # Generate response
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    temperature=0.3,
                    max_tokens=1024
                )

            answer = response.choices[0].message.content

            st.markdown(answer)

            # Store assistant response
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        except Exception as e:
            st.error(f"Unable to get a response: {e}")

# Clear chat
if st.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()
