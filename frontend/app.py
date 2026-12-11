import uuid
import requests
import streamlit as st

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Chatbot with Memory", page_icon="🤖")
st.title("🤖 AI Chatbot with Memory")
st.caption("A chatbot with conversation history and saved memory.")

if "user_id" not in st.session_state:
    st.session_state.user_id = "user_001"
if "session_id" not in st.session_state:
    st.session_state.session_id = "session_" + uuid.uuid4().hex[:8]
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.subheader("Chat settings")
    st.text_input("User ID", key="user_id")
    st.text_input("Session ID", key="session_id")
    if st.button("Start a new chat"):
        st.session_state.session_id = "session_" + uuid.uuid4().hex[:8]
        st.session_state.messages = []
        st.rerun()
    if st.button("View saved memories"):
        try:
            r = requests.get(f"{API_BASE}/memories/{st.session_state.user_id}", timeout=15)
            r.raise_for_status()
            st.json(r.json()["memories"])
        except requests.RequestException as exc:
            st.error(f"API connection error: {exc}")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Type your message...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    f"{API_BASE}/chat",
                    json={
                        "user_id": st.session_state.user_id,
                        "session_id": st.session_state.session_id,
                        "question": question
                    },
                    timeout=120
                )
                response.raise_for_status()
                answer = response.json()["answer"]
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except requests.RequestException as exc:
                st.error(f"Could not contact the API: {exc}")
