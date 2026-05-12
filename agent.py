import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from rag_core import get_retriever
import math

load_dotenv()


# -------------------------
# SAFE CALCULATOR
# -------------------------
def calculator(expression: str) -> str:
    try:
        allowed = {
            "sqrt": math.sqrt,
            "pow": pow,
            "abs": abs
        }
        return str(eval(expression, {"__builtins__": {}}, allowed))
    except Exception as e:
        return f"Erreur calcul: {str(e)}"


# -------------------------
# LOAD AGENT SIMPLE (RAG ONLY)
# -------------------------
def load_agent():

    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="llama-3.1-8b-instant",
        temperature=0,
        max_tokens=800
    )

    retriever = get_retriever()

    def run(question: str):

        q = question.lower().strip()

        # -----------------
        # CALCUL MODE
        # -----------------
        if q.startswith("calc:"):
            return calculator(question.replace("calc:", "").strip())

        # -----------------
        # RAG MODE (MARKETING ONLY)
        # -----------------
        docs = retriever.invoke(question)

        context = "\n\n".join([d.page_content for d in docs])

        system_prompt = f"""
Tu es un assistant spécialisé UNIQUEMENT en marketing.

RÈGLES STRICTES:
- Si la question n'est pas liée au marketing → réponds: "Je suis spécialisé uniquement en marketing."
- Utilise uniquement le contexte ci-dessous
- Ne réponds pas avec des connaissances générales

CONTEXTE:
{context}
"""

        response = llm.invoke(system_prompt + "\n\nQuestion: " + question)

        return response.content

    return run