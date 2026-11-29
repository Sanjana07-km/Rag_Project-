 Advanced RAG-Based Document Question Answering System

An advanced Retrieval-Augmented Generation (RAG) project that combines semantic search, keyword-based retrieval, hybrid search, reranking, and query rewriting to improve document-based question answering.

 Overview

This project enables users to ask questions about documents and receive context-aware answers based on retrieved document content.

It explores advanced retrieval techniques to improve the relevance of retrieved information and the quality of generated responses.

 Key Features

- **Document Ingestion:** Load and process PDF documents.
- **Text Embeddings:** Convert text into vector representations.
- **Semantic Search:** Retrieve relevant content using vector similarity.
- **BM25 Retrieval:** Perform keyword-based document search.
- **Hybrid Retrieval:** Combine semantic and keyword search.
- **Reciprocal Rank Fusion (RRF):** Merge multiple retrieval rankings.
- **Reranking:** Improve the relevance of retrieved chunks.
- **Query Rewriting:** Reformulate queries to improve retrieval.
- **Conversational Memory:** Maintain context across interactions.
- **Answer Generation:** Generate context-aware responses using retrieved information.
- **Agentic RAG:** Includes an experimental agent-based RAG implementation.

Architecture

1. Document Loading
2. Text Chunking
3. Embedding Generation
4. Semantic Retrieval
5. BM25 Keyword Retrieval
6. Hybrid Search and RRF
7. Reranking
8. Query Rewriting
9. Context-Aware Answer Generation
10. Conversational Memory

 Technology Stack

- Python
- Natural Language Processing (NLP)
- Sentence Transformers
- BM25
- SQLite
- Large Language Models (LLMs)
- LangChain / LangGraph (where implemented)
- Ollama (where configured)

 Project Structure


RagProject_upgrade/
├── documents/
│   ├── document_loading.py
│   ├── embeddings.py
│   └── sample.pdf
├── agentic_rag.py
├── bm25_search.py
├── conversation_memory.py
├── cosine_similarity.py
├── cross_entropy.py
├── evaluation_dataset.py
├── generate_answer.py
├── hybrid_retrieval.py
├── main.py
├── migrate_database.py
├── project_audit.py
├── query_embedding.py
├── query_rewriter.py
├── rag_database.py
├── rag_pipeline.py
├── rag_tool.py
├── rag_vectors.db
├── retrieve_chunks.py
├── store_embeddings.py
└── verify_database.py
```

 Installation

Clone the repository:

```bash
git clone https://github.com/Sanjana07-km/Rag_Project-.git
cd Rag_Project-
```

Create a virtual environment:

```bash
python -m venv rag_env
```

Activate it on Windows:

```bash
rag_env\Scripts\activate
```

Install dependencies using the project's requirements file once prepared:

```bash
pip install -r requirements.txt
```

## Running the Project

Review the configuration and database/document paths, install the required dependencies, and run the appropriate Python entry point.

## Learning Outcomes

- Understanding advanced RAG architecture.
- Implementing semantic and keyword-based retrieval.
- Combining multiple retrieval strategies.
- Improving retrieval relevance through reranking.
- Applying query rewriting and conversational memory.
- Exploring agent-based retrieval workflows.

 Author

Sanjana K M

[GitHub Profile](https://github.com/Sanjana07-km)
