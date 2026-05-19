import os
import streamlit as st
from agent import load_agent
from fpdf import FPDF

ask = load_agent()

st.set_page_config(page_title="RAG Marketing", layout="wide")

st.title("🧠 RAG Marketing Assistant (Stable)")

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------
# PDF SAFE EXPORT (NO FONT ERROR)
# ---------------------------
def create_pdf(text):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    # FIX Unicode safely (no external font needed)
    safe_text = text.encode("latin-1", "ignore").decode("latin-1")

    pdf.multi_cell(0, 10, safe_text)
    pdf.output("response.pdf")


# ---------------------------
# Upload PDF
# ---------------------------
uploaded_file = st.file_uploader("📄 Ajouter un PDF", type="pdf")

if uploaded_file:
    os.makedirs("data", exist_ok=True)

    file_path = os.path.join("data", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("PDF ajouté avec succès")


# ---------------------------
# CHAT HISTORY
# ---------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# ---------------------------
# INPUT USER
# ---------------------------
question = st.chat_input("Pose ta question marketing")

if question:

    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        response = ask(question)

        st.write(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )


# ---------------------------
# EXPORT PDF
# ---------------------------
if st.button("📄 Export PDF"):

    if st.session_state.messages:

        last_answer = st.session_state.messages[-1]["content"]

        create_pdf(last_answer)

        with open("response.pdf", "rb") as f:
            st.download_button(
                "📥 Télécharger PDF",
                f,
                file_name="response.pdf",
                mime="application/pdf"
            )


# ---------------------------
# CLEAR CHAT
# ---------------------------
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []