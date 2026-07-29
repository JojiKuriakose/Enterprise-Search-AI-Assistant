# Enterprise Search AI Assistant
### Problem Statement
Employees often struggle to quickly find accurate information from scattered internal company documents such as policies, FAQs, guides, handbooks, and announcements. This leads to wasted time, inconsistent answers, and reliance on manual searches or help from colleagues.
### Solution Overview
This project aims to build a **Retrieval-Augmented Generation (RAG)**-based Enterprise Search AI Assistant that ingests organizational knowledge, retrieves the most relevant content, and provides grounded, context-aware answers through an easy-to-use interface. The goal is to help employees access trusted information faster, improve productivity, and support better decision-making across the organization.
### Tech Stack
- **Frontend**: Streamlit
- **Backend**: Python, FastAPI, LangChain, Redis, Cohere Rerank, AzureOpenAI GPT 5.2
- **Database**: Postgres pgVector store
- **Monitoring & Observability**: LangSmith
- **Evaluation**: RAGAS
- **Deployment**: Docker Containers
### Key Features
- Hybrid RAG backend with document ingestion, embedding-based retrieval, and LLM chaining.
- Support for multiple document types and categories.
- Vector store indexing and caching layers for efficient semantic search and retrieval.
- Built-in evaluation workflows for measuring retrieval/QA performance.
- Lightweight frontend integration with a Python app and Docker-ready deployment.

