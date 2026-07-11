# AryaAI 📚
AryaAI is a modular personal AI assistant built with FastAPI, LangGraph, MCP, ChatGroq, and FAISS. It supports document research, tool calling, memory, and can be extended with custom MCP tools.

## Features

- 📄 **PDF Upload**: Upload research papers and documents
- 🔍 **Semantic Search**: Retrieve relevant information using FAISS vector database
- 💬 **AI Chat**: Ask questions using local Qwen LLM via Ollama
- 📚 **Citation**: Automatic source tracking with page numbers
- 💾 **Conversation Memory**: Track conversation history by thread

## Architecture

- **Backend**: FastAPI server with LangGraph for RAG workflow
- **Frontend**: Streamlit web interface
- **Vector Store**: FAISS for document embeddings
- **LLM**: Local Qwen model running via Ollama

## Setup

### Prerequisites

- Python 3.10+
- Ollama installed with Qwen model
- Virtual environment recommended

### Installation

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. Start Ollama service
2. Start the backend server:
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

3. In a new terminal, start the frontend:
   ```bash
   streamlit run frontend/app.py
   ```

The application will be available at `http://localhost:8501`

## Project Structure

```
backend/
├── app/
│   ├── api/            # FastAPI endpoints
│   ├── database/       # SQLite memory management
│   ├── graph/          # LangGraph RAG workflow
│   ├── llm/            # LLM integration (Qwen)
│   ├── parser/         # PDF parsing
│   ├── retriever/      # Vector search
│   ├── vectorstore/    # FAISS management
│   └── config/         # Settings
frontend/
├── app.py              # Streamlit UI
└── api.py              # API client
```

## Usage

1. Upload a PDF document from the sidebar
2. Ask questions about the document
3. View AI responses with source citations
4. Clear chat history as needed
