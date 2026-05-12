import streamlit as st
from agent import load_agent

agent = load_agent()

st.set_page_config(page_title="RAG Marketing", layout="wide")

st.title("🧠 Assistant Marketing (RAG sécurisé)")

if "messages" not in st.session_state:
    st.session_state.messages = []

# afficher chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# input
question = st.chat_input("Pose ta question marketing")

if question:

    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        response = agent(question)

        st.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})