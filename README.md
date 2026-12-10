# RAG Pipeline with Hybrid Search Over Internal Documents

## Overview

A Retrieval-Augmented Generation (RAG) system designed to
retrieve relevant information from internal documents and
generate grounded answers with verifiable citations.

The system combines dense semantic retrieval and sparse
lexical retrieval to improve document retrieval quality.

## Project Objectives

- Build a modular document ingestion and processing pipeline.
- Implement dense and sparse document retrieval.
- Combine retrieval rankings using Reciprocal Rank Fusion (RRF).
- Improve retrieval relevance through cross-encoder reranking.
- Generate grounded answers with source citations.
- Implement citation verification and reliability mechanisms.
- Evaluate retrieval and generation performance.
- Provide a REST API and an interactive user interface.

## Planned Architecture

Document Ingestion
→ Text Extraction
→ Chunking and Metadata
→ Dense and Sparse Indexing
→ Hybrid Retrieval
→ Reciprocal Rank Fusion
→ Cross-Encoder Reranking
→ Grounded Answer Generation
→ Citation Verification

## Planned Technology Stack

| Component            | Technology                          |
| -------------------- | ----------------------------------- |
| Programming Language | Python 3.11                         |
| Document Processing  | pypdf, BeautifulSoup                |
| Dense Embeddings     | BAAI/bge-small-en-v1.5              |
| Baseline Embeddings  | all-MiniLM-L6-v2                    |
| Vector Database      | ChromaDB                            |
| Sparse Retrieval     | BM25 (rank_bm25)                    |
| Rank Fusion          | Reciprocal Rank Fusion              |
| Reranking            | cross-encoder/ms-marco-MiniLM-L6-v2 |
| LLM Generation       | Gemini / Groq APIs                  |
| Backend              | FastAPI, Pydantic v2                |
| Frontend             | Streamlit                           |
| Testing              | pytest                              |
| Deployment           | Docker Compose                      |
| Version Control      | Git and GitHub                      |

## Dataset

A selected subset of the publicly available GitLab Handbook
will be used as the document corpus for development and
evaluation.

## Evaluation Strategy

Retrieval experiments will compare:

1. Sparse retrieval (BM25)
2. Dense retrieval
3. Hybrid retrieval with RRF
4. Hybrid retrieval with cross-encoder reranking

Retrieval metrics will include Precision@K, Recall@K, MRR,
nDCG and retrieval latency.

Generation evaluation will assess answer quality,
groundedness and citation reliability.

## Local Setup (macOS / Linux)

Requires Python 3.11.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Configure API credentials locally when required.
Never commit the .env file.

## Project Status

Under active development.

The development environment and initial repository
structure are being established. RAG components have
not yet been implemented.

## Team and Responsibilities

### Pradeepti — Member A

**Role:** Retrieval & Search Engineer

Responsibilities:

- Document ingestion and preprocessing
- Document chunking and metadata management
- Dense retrieval using sentence embeddings and ChromaDB
- Sparse retrieval using BM25
- Reciprocal Rank Fusion (RRF)
- Cross-encoder reranking
- Retrieval evaluation
- FastAPI retrieval endpoints
- Docker-based deployment

## Documentation

- [Project State](PROJECT_STATE.md)
- [Task Allocation](TASKS.md)
- [System Architecture](docs/ARCHITECTURE.md)
- [Technical Decisions](docs/DECISIONS.md)
