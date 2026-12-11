# Enterprise Policy Document Hybrid RAG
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
### Application Architecture

<img width="1536" height="1024" alt="rag_architecture" src="https://github.com/user-attachments/assets/a539b21a-1613-4669-8aff-1ff0c9d1373e" />

### Application Demo
to be uploaded
### Metrics
  **Performance metrics**
   | Metric | Trace Count | LLM Latency (p99) | Total Tokens | Total Cost |
   | :---: | :---: | :---: | :---: | :---: |
   | Score | 1 | 3.65s | 841 | $0.01 |

   | Metric | Before Caching | After Caching |
   | :---: | :---: | :---: |
   | Latency (API)| 8.23s | 4.49s |

   | Metric | Tokens | Cost |
   | :---: | :---: | :---: |
   | After Reranking| 524 | $0.001575 |
   
   **Evaluation Metrics**
   | Metric | Faithfulness | Answer Relevancy | Context Precision | Context Recall
   | :--- | :---: | :---: | :---: | :---: |
   | Score (Avg.) | 1.000 | 0.907 | 0.667 | 1.000 |

  
   
   
   


