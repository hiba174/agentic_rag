import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from sentence_transformers import CrossEncoder

from rag_core import get_retriever

load_dotenv()

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def load_agent():

    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    retriever = get_retriever()

    def ask(question: str):

        docs = retriever.invoke(question)

        if not docs:
            return "Aucun document trouvé."

        pairs = [[question, d.page_content] for d in docs]
        scores = reranker.predict(pairs)

        ranked = sorted(zip(scores, docs), key=lambda x: x[0], reverse=True)

        top_docs = [d for _, d in ranked[:3]]
        context = "\n\n".join([d.page_content for d in top_docs])

        prompt = f"""
Tu es un assistant marketing intelligent.

UTILISE UNIQUEMENT le contexte.

CONTEXTE:
{context}

QUESTION:
{question}
"""

        return llm.invoke(prompt).content

    return ask