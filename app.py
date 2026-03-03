import streamlit as st
import requests
import json

st.set_page_config(page_title="Cybersecurity AI Assistant")
st.title("🔐Neuro Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Ask a cybersecurity question..."):

    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # System prompt to make it cybersecurity-focused
    system_prompt = """
    You are a professional cybersecurity expert assistant.
    Answer clearly and professionally.
    """

    full_prompt = system_prompt + "\nUser: " + prompt

    # Call Ollama API
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": full_prompt,
            "stream": False
        }
    )

    result = response.json()["response"]

    # Add assistant response
    st.session_state.messages.append({"role": "assistant", "content": result})
    with st.chat_message("assistant"):
        st.markdown(result)