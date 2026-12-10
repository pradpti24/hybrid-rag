
# Project Task Allocation

## Member A - Pradeepti

Role: Retrieval & Search Engineer

### Foundation
- [x] Understand RAG architecture
- [x] Configure Python 3.11 environment
- [x] Configure dependency management
- [x] Initialize local Git repository
- [x] Create project skeleton
- [ ] Complete initial documentation
- [ ] Configure shared GitHub repository

### Document Processing
- [ ] Prepare GitLab Handbook corpus subset
- [ ] Implement document ingestion
- [ ] Implement PDF, HTML and Markdown extraction
- [ ] Implement text cleaning
- [ ] Implement chunking and overlap
- [ ] Define and preserve document metadata

### Dense Retrieval
- [ ] Understand Sentence Transformers
- [ ] Implement baseline embeddings
- [ ] Implement BGE embeddings
- [ ] Configure persistent ChromaDB
- [ ] Implement cosine similarity retrieval

### Sparse and Hybrid Retrieval
- [ ] Implement BM25 indexing
- [ ] Implement BM25 retrieval
- [ ] Implement Reciprocal Rank Fusion
- [ ] Implement cross-encoder reranking
- [ ] Test the complete retrieval pipeline

### Retrieval Evaluation
- [ ] Prepare retrieval evaluation dataset
- [ ] Implement Precision@K and Recall@K
- [ ] Implement MRR and nDCG
- [ ] Measure retrieval latency
- [ ] Compare retrieval configurations
- [ ] Document experimental results

### Backend and Deployment
- [ ] Create FastAPI application skeleton
- [ ] Implement /v1/ingest endpoint
- [ ] Implement /v1/documents endpoint
- [ ] Implement /v1/retrieve endpoint
- [ ] Implement retrieval unit tests
- [ ] Configure Docker and Docker Compose

---

## Member B - Anikait

Role: Generation & Reliability Engineer

### Foundation
- [ ] Confirm local development environment
- [ ] Synchronize shared GitHub repository
- [ ] Understand RAG generation architecture

### LLM Generation
- [ ] Configure LLM provider integration
- [ ] Implement grounded prompt construction
- [ ] Implement answer generation
- [ ] Implement structured source citations

### Reliability
- [ ] Implement citation verification
- [ ] Implement claim verification
- [ ] Implement insufficient-context handling
- [ ] Implement error and failure handling
- [ ] Test generation reliability

### Generation Evaluation
- [ ] Prepare generation evaluation dataset
- [ ] Evaluate answer quality
- [ ] Evaluate groundedness
- [ ] Evaluate citation accuracy
- [ ] Document experimental results

### Backend and Frontend
- [ ] Implement /v1/ask endpoint
- [ ] Implement generation unit tests
- [ ] Develop Streamlit interface
- [ ] Connect UI to backend API

---

## Shared Responsibilities

- [ ] Agree on retrieval-generation interface
- [ ] Finalize shared Pydantic schemas
- [ ] Review each other's pull requests
- [ ] Maintain PROJECT_STATE.md
- [ ] Maintain architecture documentation
- [ ] Record significant technical decisions
- [ ] Integrate retrieval and generation pipelines
- [ ] Perform end-to-end testing
- [ ] Verify deployment
- [ ] Prepare final README and demonstration

## Definition of Done

A task is considered complete when:

1. Its implementation meets the agreed requirements.
2. Relevant tests have passed.
3. Necessary documentation has been updated.
4. No confidential credentials are exposed.
5. Changes have been reviewed and merged when applicable.

## Collaboration Rules

- Work on individual feature branches.
- Avoid direct commits to main after branch protection.
- Open pull requests for changes.
- Review changes before merging.
- Synchronize with main regularly.
- Communicate interface changes before implementation.
- Update individual progress at the end of each working day.
- Never commit API keys, virtual environments or generated indexes.
