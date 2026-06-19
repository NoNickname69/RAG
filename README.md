# 📚 ResearchGPT

A Retrieval-Augmented Generation (RAG) chatbot built with LangChain, Groq, Ollama Embeddings, FAISS, and Streamlit.

ResearchGPT allows users to ask natural language questions about a collection of research papers. It retrieves the most relevant document chunks using semantic search and generates grounded responses using a Large Language Model.

---

## 💡 Key Takeaways

This project was my first complete Retrieval-Augmented Generation (RAG) application. Instead of only following a tutorial, I refactored the project into a modular architecture and learned how the different components of a modern AI application work together.

Some of the most valuable concepts I learned include:

- Semantic search using embeddings instead of keyword matching.
- Building and querying vector databases with FAISS.
- Retrieval-Augmented Generation (RAG) using LangChain.
- Prompt engineering for grounded responses.
- Using Groq-hosted LLMs alongside locally generated embeddings with Ollama.
- Building interactive AI applications with Streamlit.
- Structuring Python projects for maintainability and scalability.
- Troubleshooting dependency conflicts, model deprecations, and API integration issues.

---

## Features

- 📄 PDF document ingestion
- ✂️ Automatic text chunking
- 🧠 Local embeddings using Ollama (`nomic-embed-text`)
- 🔍 Semantic search with FAISS
- 🤖 Fast inference using Groq LLMs
- 💬 ChatGPT-style Streamlit interface
- 📚 Source citations for every response
- 🗂 Modular project architecture

---

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq
- Ollama
- FAISS
- dotenv

---

## Project Structure

```text
Rag/
│
├── main.py                 # Streamlit application
│
├── src/
│   ├── ingestion.py        # PDF ingestion & vector creation
│   ├── rag.py              # Retrieval chain
│   ├── prompts.py          # Prompt templates
│   └── __init__.py
│
├── research_papers/        # PDFs
│
├── faiss_index/            # Vector database
│
├── notebook/
│   └── main.ipynb          # Development notebook
│
├── requirements.txt
└── .env                    # Local environment variables, NOT committed
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ResearchGPT.git
cd ResearchGPT
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

---

## Install Ollama

Download Ollama:

https://ollama.com

Pull the embedding model

```bash
ollama pull nomic-embed-text
```

---

## Create the Vector Database

Run

```bash
python script.py
```

(or call `create_vector_store()` from `src.ingestion`)

This will:

- Load PDFs
- Split them into chunks
- Create embeddings
- Build the FAISS vector database

---

## Run the App

```bash
streamlit run main.py
```

---

## Current Features

- Semantic document search
- PDF-based question answering
- Source document references
- Chat history
- Clean Streamlit UI

---

## Planned Features

- PDF upload from UI
- Streaming responses
- Conversation memory
- Multiple chats
- Better retrieval (MMR + reranking)
- Dark mode improvements
- PDF previews
- Deployment

---

## Screenshots

_Add screenshots here once the UI is finalized._

---

## License

MIT License