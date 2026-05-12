import streamlit as st
from rag_core import get_retriever
from langchain_groq import ChatGroq
from langchain_core.tools import Tool
from langgraph.prebuilt import create_react_agent
import os
from dotenv import load_dotenv

load_dotenv()

# ⚡ CACHE LLM + AGENT (TRÈS IMPORTANT)
@st.cache_resource
def load_agent():

    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    retriever = get_retriever()

    retriever_tool = Tool(
        name="search_docs",
        func=lambda q: retriever.invoke(q),
        description="Recherche dans les PDF"
    )

    tools = [retriever_tool]

    agent = create_react_agent(llm, tools)

    return agent


# 🚀 charger UNE SEULE FOIS
agent = load_agent()

st.title("🧠 Agentic RAG (FAST STREAMLIT)")

question = st.text_input("Pose ta question")

if st.button("Envoyer"):
    if question:
        result = agent.invoke({"messages": [("user", question)]})
        st.write(result["messages"][-1].content)