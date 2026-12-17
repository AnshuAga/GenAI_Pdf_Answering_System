# 📚 GenAI PDF Question Answering System

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask natural language questions based on their contents. The system retrieves the most relevant document sections using semantic search and generates context-aware responses using a Large Language Model (LLM).

---

## 🚀 Features

- Upload and process PDF documents
- Extract text using PyPDF2
- Split documents into optimized chunks
- Generate vector embeddings for semantic search
- Store embeddings using FAISS
- Retrieve relevant document chunks based on user queries
- Generate context-aware responses using LangChain and an LLM
- Interactive web interface built with Streamlit

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- FAISS
- PyPDF2
- OpenAI / Gemini / Ollama (LLM)
- HuggingFace Embeddings (optional)

---

## 🏗️ System Architecture

```
                PDF Document
                      │
                      ▼
              Text Extraction
                  (PyPDF2)
                      │
                      ▼
             Document Chunking
      (RecursiveCharacterTextSplitter)
                      │
                      ▼
             Vector Embeddings
                      │
                      ▼
              FAISS Vector Store
                      │
          User asks a Question
                      │
                      ▼
         Semantic Similarity Search
                      │
                      ▼
         Relevant Context Retrieved
                      │
                      ▼
        Large Language Model (LLM)
                      │
                      ▼
             Context-Aware Answer
```

---

## 📂 Project Structure

```
GenAI-PDF-Question-Answering-System/
│
├── myChatBot.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/<YOUR_USERNAME>/GenAI-PDF-Question-Answering-System.git
```

### Navigate to the project

```bash
cd GenAI-PDF-Question-Answering-System
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run myChatBot.py
```

---

## 🔑 API Configuration

If using OpenAI:

```python
OPENAI_API_KEY = "YOUR_API_KEY"
```

Or configure your preferred LLM provider such as Gemini or Ollama.

> **Note:** Never commit your API keys to GitHub.


## 🎯 Future Improvements

- Multiple PDF support
- Chat history
- Citation with page numbers
- OCR support for scanned PDFs
- Persistent vector database
- Support for DOCX and PPT files
- Local LLM integration using Ollama
- Improved retrieval using hybrid search

---

## 📚 Key Concepts Used

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Embeddings
- FAISS Vector Database
- Prompt Engineering
- LangChain
- Large Language Models (LLMs)

---

