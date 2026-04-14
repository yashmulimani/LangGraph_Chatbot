# 🤖 LangGraph Chatbot

A production-ready conversational AI chatbot built using **LangGraph**, **LangChain**, and **Streamlit**. This project demonstrates how to create **stateful**, **multi-threaded**, and **real-time streaming** conversational AI applications powered by **Groq's LLaMA 3.1 model**.

The chatbot maintains conversation context across multiple chat sessions using unique thread IDs and streams AI responses token-by-token, providing a seamless and interactive user experience.

---

## 🌟 Overview

The **LangGraph Chatbot** showcases the integration of LangGraph’s state management with a Streamlit-based user interface. Each conversation is associated with a unique `thread_id`, enabling users to switch between multiple chat sessions while preserving context. The application leverages Groq’s high-performance inference for fast and efficient responses.

---

## ✨ Key Features

- 🧠 **Stateful Conversations** – Maintains chat history using LangGraph’s checkpointing mechanism.
- 🔀 **Multi-Threaded Chat Sessions** – Supports multiple conversations with unique `thread_id`s.
- ⚡ **Real-Time Streaming Responses** – Streams AI responses token-by-token for a smooth user experience.
- 🧩 **Modular Architecture** – Clean separation between backend and frontend components.
- 🔐 **Secure Environment Configuration** – Uses `.env` files to manage API keys.
- 🚀 **High-Performance LLM** – Powered by Groq’s LLaMA 3.1 model.
- 📦 **Lightweight & Extensible** – Easily extendable with RAG, tools, or persistent databases.
- 🛠️ **Production-Ready Structure** – Follows industry best practices for scalability and maintainability.

---

## 🏗️ Architecture
+---------------------------+
| Streamlit UI |
| - Chat Interface |
| - Thread Management |
| - Streaming Responses |
+------------+--------------+
|
v
+---------------------------+
| LangGraph Backend |
| - StateGraph Workflow |
| - Chat Node (LLM Call) |
| - InMemory Checkpointer |
+------------+--------------+
|
v
+---------------------------+
| Groq LLM API |
| (LLaMA 3.1 Model) |
+---------------------------+


---

## 📁 Project Structure


langgraph-chatbot/
│
├── langgraph_backend.py
├── streamlit_frontend_threading_1.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md


### 📄 File Descriptions

| File | Description |
|------|-------------|
| `langgraph_backend.py` | Defines the LangGraph workflow, state management, and LLM integration. |
| `streamlit_frontend_threading_1.py` | Streamlit UI with multi-threaded conversations and streaming responses. |
| `requirements.txt` | Lists all Python dependencies required to run the project. |
| `.env.example` | Template for environment variables (API keys). |
| `.gitignore` | Ensures sensitive and unnecessary files are not committed. |

---

## ⚙️ Tech Stack

| Category | Technology |
|---------|------------|
| **LLM Framework** | LangGraph, LangChain |
| **Model Provider** | Groq (LLaMA 3.1) |
| **Frontend** | Streamlit |
| **Language** | Python 3.10+ |
| **Environment Management** | python-dotenv |
| **State Management** | LangGraph `InMemorySaver` |
| **Streaming** | LangGraph `workflow.stream()` |

---