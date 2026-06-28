# 📚 RAG Book Assistant

A Retrieval-Augmented Generation (RAG) system that allows you to upload PDF documents and ask questions using Mistral AI and LangChain.

## Features

- PDF document loading and chunking
- Vector embeddings using Mistral AI
- ChromaDB for vector storage and similarity search
- MMR (Maximal Marginal Relevance) retrieval
- Interactive Streamlit web UI
- CLI-based question answering

## Tech Stack

- **LLM**: Mistral AI (mistral-small-2506)
- **Embeddings**: Mistral AI (mistral-embed)
- **Framework**: LangChain
- **Vector Store**: ChromaDB
- **UI**: Streamlit
- **Document Loaders**: PyPDF, WebBaseLoader, TextLoader

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/rag-project.git
   cd rag-project
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Create a `.env` file with your API key:
   ```
   MISTRAL_API_KEY=your_api_key_here
   ```

## Usage

### Streamlit Web App
```bash
streamlit run app.py
```

### CLI
```bash
python create_database.py   # Create vector database from PDF
python main.py              # Ask questions from the terminal
```

## Project Structure

```
├── app.py                  # Streamlit web interface
├── main.py                 # CLI-based RAG Q&A
├── create_database.py      # Script to create vector database
├── document loaders/       # Document loading examples
├── retrievers/             # Retriever examples (arxiv, MMR, multi-query)
├── vector store/           # Vector store examples
└── requirements.txt        # Python dependencies
```
