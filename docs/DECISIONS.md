# Architecture Decision Records

## Purpose

This document records significant technical decisions,
their rationale, alternatives and trade-offs.

Decisions may be revised based on experimental evidence
and implementation constraints.

---

## ADR-001: Python 3.11

Status: Accepted

Decision:
Use Python 3.11 for the project.

Rationale:

- Compatibility with the planned Python ecosystem.
- Consistent development environment across team members.
- Mature library support.

Alternatives:

- Newer Python releases.
- Conda-based environment management.

Trade-offs:

- Does not provide the newest Python language features.

---

## ADR-002: Virtual Environment and Dependency Management

Status: Accepted

Decision:
Use venv, pip and pinned requirements.txt dependencies.

Rationale:

- Lightweight environment isolation.
- Reproducible package installation.
- Simple setup across development machines.

Alternatives:

- Conda.
- Poetry.

Trade-offs:

- Dependency versions require careful maintenance.
- Platform-specific compatibility must be verified.

---

## ADR-003: Embedding Model Selection

Status: Accepted; experimental validation pending

Decision:
Use BAAI/bge-small-en-v1.5 as the primary embedding model
and all-MiniLM-L6-v2 as the baseline.

Rationale:

- Compact pretrained embedding models.
- Suitable candidates for local experimentation.
- Enables comparative retrieval evaluation.
- Modest computational requirements relative to larger models.

Alternatives:

- Larger embedding models.
- Commercial embedding APIs.

Trade-offs:

- Smaller models may sacrifice retrieval quality.
- Model performance must be evaluated on the selected corpus.

---

## ADR-004: ChromaDB for Dense Retrieval

Status: Accepted; experimental validation pending

Decision:
Use ChromaDB PersistentClient with cosine distance space.

Rationale:

- Persistent local vector storage.
- Metadata management.
- Python integration.
- Suitable for the planned project scale.

Alternatives:

- FAISS.
- Qdrant.
- Managed vector database services.

Trade-offs:

- Additional storage and database overhead.
- Performance must be evaluated on the actual corpus.

---

## ADR-005: Hybrid Retrieval

Status: Accepted; experimental validation pending

Decision:
Combine dense semantic retrieval with BM25 sparse retrieval.

Rationale:

- Dense retrieval captures semantic relationships.
- BM25 captures lexical matches and technical terminology.
- Both approaches may provide complementary candidates.

Alternatives:

- Dense-only retrieval.
- Sparse-only retrieval.

Trade-offs:

- Increased implementation complexity.
- Additional indexing and retrieval overhead.

---

## ADR-006: Reciprocal Rank Fusion

Status: Accepted; experimental validation pending

Decision:
Use a custom Reciprocal Rank Fusion implementation.

Rationale:

- Combines rankings from heterogeneous retrieval methods.
- Avoids directly combining incompatible relevance scores.
- Provides a simple rank-based fusion mechanism.

Alternatives:

- Weighted score fusion.
- Learned ranking methods.

Trade-offs:

- Does not directly account for score magnitudes.
- Fusion parameters require evaluation.

---

## ADR-007: Cross-Encoder Reranking

Status: Accepted; experimental validation pending

Decision:
Use cross-encoder/ms-marco-MiniLM-L6-v2 to rerank
a limited set of retrieved candidates.

Rationale:

- Jointly processes query and document chunk.
- Provides a more detailed relevance assessment.
- Restricting reranking to selected candidates limits cost.

Alternatives:

- No reranking.
- Larger cross-encoder models.
- LLM-based reranking.

Trade-offs:

- Increased retrieval latency.
- Additional computational and memory requirements.

---

## ADR-008: Modular Retrieval and Generation

Status: Accepted

Decision:
Maintain separate retrieval and generation components
connected through a standardized interface.

Rationale:

- Separation of concerns.
- Loose coupling.
- Independent development and testing.
- Easier component replacement and maintenance.

Trade-offs:

- Requires agreement on shared data contracts.
- Interface changes require coordination.

---

## ADR-009: Backend and Frontend

Status: Accepted

Decision:
Use FastAPI, Pydantic v2 and Streamlit.

Rationale:

- FastAPI provides REST API development capabilities.
- Pydantic provides structured data validation.
- Streamlit enables rapid interactive UI development.

Alternatives:

- Flask.
- Django.
- React-based frontend.

Trade-offs:

- Streamlit provides less frontend customization
  than dedicated frontend frameworks.

---

## ADR-010: Configuration and Credential Management

Status: Accepted

Decision:
Use environment variables and python-dotenv.

Rationale:

- Separate credentials from application source code.
- Support local configuration.
- Reduce accidental credential exposure.

Requirements:

- Never commit .env.
- Maintain .env.example without actual credentials.
- Exclude confidential configuration from version control.

---

## ADR-011: Deployment

Status: Accepted; implementation pending

Decision:
Use Docker Compose for deployment.

Rationale:

- Reproducible service configuration.
- Consistent deployment environments.
- Simplified backend and frontend orchestration.

Trade-offs:

- Additional configuration and debugging requirements.
- Local resource consumption must be monitored.

---

## Pending Technical Decisions

- Corpus size and document selection criteria.
- Chunk size and overlap.
- Text preprocessing and tokenization strategy.
- Dense and sparse retrieval candidate counts.
- RRF smoothing parameter.
- Cross-encoder reranking candidate count.
- Final context size.
- Shared Pydantic schemas and API contracts.
- Primary and fallback LLM providers.
- Citation and claim verification strategy.
- Evaluation dataset construction.
- Performance and latency targets.

These decisions will be finalized through implementation,
joint discussion and experimental evaluation.

## Decision Update Protocol

For every significant new decision, record:

- Decision identifier and title.
- Status.
- Context and rationale.
- Alternatives considered.
- Trade-offs.
- Supporting experimental evidence, when available.
