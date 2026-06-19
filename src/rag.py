import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain,
)

from .prompts import RAG_PROMPT


load_dotenv()


DB_PATH = "faiss_index"


llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="openai/gpt-oss-120b",
)


def load_vector_store():

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vectorstore = FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True,
    )

    return vectorstore


def create_chain():

    vectorstore = load_vector_store()

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    document_chain = create_stuff_documents_chain(
        llm,
        RAG_PROMPT,
    )

    chain = create_retrieval_chain(
        retriever,
        document_chain,
    )

    return chain


def ask(chain, question):

    return chain.invoke(
        {
            "input": question
        }
    )