import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATA_DIR = "data"
INDEX_DIR = "faiss_index"

# ⚡ CACHE embeddings (IMPORTANT)
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def load_docs():
    docs = []
    for file in os.listdir(DATA_DIR):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(DATA_DIR, file))
            docs.extend(loader.load())
    return docs


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )
    return splitter.split_documents(docs)


# ⚡ FAST FAISS LOADER
def get_vectorstore():
    embeddings = get_embeddings()

    if os.path.exists(INDEX_DIR):
        print("⚡ Loading FAISS...")
        return FAISS.load_local(
            INDEX_DIR,
            embeddings,
            allow_dangerous_deserialization=True
        )

    print("⏳ Building FAISS (1st time only)...")

    docs = load_docs()
    chunks = split_docs(docs)

    db = FAISS.from_documents(chunks, embeddings)
    db.save_local(INDEX_DIR)

    return db


def get_retriever():
    db = get_vectorstore()
    return db.as_retriever(search_kwargs={"k": 3})