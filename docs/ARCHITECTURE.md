
# System Architecture

## 1. Overview

The project follows a modular Retrieval-Augmented Generation
architecture combining dense semantic retrieval, sparse lexical
retrieval, rank fusion, reranking and grounded answer generation.

The architecture is divided into two primary pipelines:

- Offline document ingestion and indexing
- Online retrieval and answer generation

All components described below are planned unless explicitly
marked as implemented.

## 2. High-Level Architecture

```mermaid
flowchart TD
    A[Document Corpus] --> B[Document Ingestion]
    B --> C[Text Extraction and Cleaning]
    C --> D[Chunking and Metadata]
    D --> E[Dense Embeddings]
    D --> F[BM25 Index]
    E --> G[ChromaDB]

    H[User Query] --> I[Dense Retrieval]
    H --> J[Sparse Retrieval]
    G --> I
    F --> J

    I --> K[Reciprocal Rank Fusion]
    J --> K
    K --> L[Cross-Encoder Reranking]
    L --> M[Ranked Context and Metadata]
    M --> N[Grounded Prompt Construction]
    N --> O[LLM Generation]
    O --> P[Citation and Claim Verification]
    M --> P
    P --> Q[Final Answer with Citations]
```

## 3. Offline Indexing Pipeline

Owner: Member A - Pradeepti

### Document Ingestion

- Collect a selected public GitLab Handbook corpus.
- Support PDF, HTML and Markdown document extraction.
- Normalize and clean extracted text.
- Preserve source information.

### Chunking and Metadata

- Divide documents into manageable text chunks.
- Preserve contextual continuity through chunk overlap.
- Assign stable document and chunk identifiers.
- Associate source metadata with each chunk.

### Dense Indexing

- Generate embeddings using Sentence Transformers.
- Use BAAI/bge-small-en-v1.5 as the primary model.
- Use all-MiniLM-L6-v2 as the baseline model.
- Store embeddings in persistent ChromaDB collections.
- Use cosine similarity for dense retrieval.

### Sparse Indexing

- Tokenize document chunks.
- Construct a BM25 index using rank_bm25.
- Preserve mappings between indexed chunks and metadata.

## 4. Online Retrieval Pipeline

Owner: Member A - Pradeepti

1. Receive the user query.
2. Generate the query embedding.
3. Retrieve dense candidates from ChromaDB.
4. Retrieve sparse candidates using BM25.
5. Combine candidate rankings using Reciprocal Rank Fusion.
6. Rerank selected candidates using a cross-encoder.
7. Return ranked chunks with metadata.

Retrieval parameters will be finalized through evaluation.

## 5. Generation and Reliability Pipeline

Owner: Member B - Anikait

1. Receive the user query and retrieved context.
2. Construct a grounded prompt.
3. Generate an answer using the selected LLM provider.
4. Associate answer statements with source citations.
5. Verify citations and supported claims.
6. Handle insufficient context and generation failures.
7. Return the final answer and supporting sources.

## 6. Integration Boundary

The retrieval component provides ranked document chunks
and associated metadata to the generation component.

Proposed information exchanged:

- Document identifier
- Chunk identifier
- Chunk text
- Source information
- Retrieval rank
- Relevance scores, where applicable

Exact field names, types and validation rules will be
finalized jointly using Pydantic models.

The generation component must not depend directly on the
internal implementation of the retrieval algorithms.

## 7. API Architecture

FastAPI will provide the backend REST interface.

| Endpoint | Purpose | Owner |
|---|---|---|
| /v1/ingest | Ingest documents | Member A |
| /v1/documents | Access document information | Member A |
| /v1/retrieve | Retrieve ranked context | Member A |
| /v1/ask | Generate grounded answers | Member B |

HTTP methods, request schemas, response schemas and error
contracts will be finalized before endpoint implementation.

Streamlit will serve as the user-facing interface.

## 8. Evaluation Architecture

### Retrieval Evaluation

- Precision@K
- Recall@K
- Mean Reciprocal Rank (MRR)
- Normalized Discounted Cumulative Gain (nDCG)
- Retrieval latency

Compare sparse, dense, hybrid and reranked retrieval.

### Generation Evaluation

- Answer quality
- Groundedness
- Citation accuracy
- Claim support
- Reliability under insufficient context

## 9. Security and Configuration

- Store API credentials in local environment variables.
- Never commit confidential credentials.
- Exclude generated indexes and model caches from Git.
- Use pinned Python dependencies.
- Treat retrieved document content as untrusted data.
- Avoid interpreting document instructions as system instructions.

## 10. Deployment

- Python 3.11
- FastAPI backend
- Streamlit frontend
- Persistent document indexes
- Docker Compose

## 11. Current Status

Architecture planning completed.

Component implementation, interface finalization,
integration testing and deployment remain pending.
