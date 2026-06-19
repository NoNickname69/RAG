import os

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter


DATA_PATH = "research_papers"
DB_PATH = "faiss_index"


def create_vector_store():

    print("Loading PDFs...")

    loader = PyPDFDirectoryLoader(DATA_PATH)
    docs = loader.load()

    print(f"Loaded {len(docs)} documents.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = splitter.split_documents(docs)

    print(f"Created {len(chunks)} chunks.")

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings,
    )

    vectorstore.save_local(DB_PATH)

    print("Vector Store Saved!")