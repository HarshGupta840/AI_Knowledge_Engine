# Enterprise Knowledge Intelligence Engine

## Complete Project Handoff Summary

**Project:** Enterprise Knowledge Intelligence Engine  
**Company scenario:** TechNova (fictional enterprise)  
**Role objective:** AI Engineer  
**Development environment:** Windows 11, Python, VS Code  
**Current stage:** Vector database ingestion completed; semantic retrieval is the next task.

---

# 1. Project Objective

I am building an enterprise-grade RAG (Retrieval-Augmented Generation) application to demonstrate my AI Engineering skills in an upcoming interview.

The system should answer questions using multiple enterprise documents, understand relationships between services, teams and incidents, retrieve relevant evidence, and generate answers with citations.

### Example use case

A user asks:

"Why are payments failing when authentication is unavailable?"

The system should:

1. Understand the question.
2. Retrieve relevant payment and authentication documentation.
3. Identify relationships between the services.
4. Retrieve relevant incident information.
5. Generate an answer based on retrieved evidence.
6. Provide citations to supporting documents.
7. Respect user access permissions.

### Main technologies planned

- Python
- PostgreSQL
- Sentence Transformers
- Qdrant
- Neo4j
- LangChain (where useful)
- LLM integration
- FastAPI
- Docker (later)

---

# 2. Enterprise Scenario

We created a fictional company called TechNova.

### Services

1. Payment Service
2. Authentication Service
3. Notification Service
4. Order Management Service
5. Inventory Service

### Teams

1. Payments Team
2. Platform Team
3. Communications Team
4. Commerce Team
5. Supply Chain Team

### Service ownership

| Service                  | Owner               |
| ------------------------ | ------------------- |
| Payment Service          | Payments Team       |
| Authentication Service   | Platform Team       |
| Notification Service     | Communications Team |
| Order Management Service | Commerce Team       |
| Inventory Service        | Supply Chain Team   |

### Service dependencies

- Order Management Service DEPENDS_ON Payment Service.
- Payment Service DEPENDS_ON Authentication Service.
- Order Management Service DEPENDS_ON Inventory Service.
- Payment Service DEPENDS_ON Notification Service.

### Knowledge graph entities

- Service
- Team
- Incident

### Relationships

- DEPENDS_ON
- OWNED_BY
- AFFECTED_BY

Example multi-hop relationship:

Order Management Service → Payment Service → Authentication Service → Incident.

This will help us answer questions requiring information across multiple documents and relationships.

---

# 3. Database Architecture

We decided to use separate storage systems according to their responsibilities.

| Technology             | Responsibility                                 |
| ---------------------- | ---------------------------------------------- |
| PostgreSQL             | Structured records and document metadata       |
| Local document storage | Original Markdown/PDF files                    |
| Qdrant                 | Document chunk embeddings and vector retrieval |
| Neo4j                  | Knowledge graph and relationships              |
| Python application     | Connects all components                        |

Important architectural decision:

PostgreSQL stores document metadata, not the full document contents.

Original documents are stored in the project's `data/raw/` directory during development. In production, this can be replaced with S3, Azure Blob Storage or another object storage system.

We use `storage_uri` instead of hardcoded Windows file paths so that storage can be changed later.

---

# 4. PostgreSQL — Completed

We created the database `enterprise_knowledge_db`.

Nine tables were created:

1. teams
2. services
3. service_dependencies
4. incidents
5. incident_affected_services
6. documents
7. document_related_services
8. users
9. user_team_memberships

We successfully:

- Inserted five teams.
- Inserted five services.
- Inserted four service dependencies.
- Inserted five incidents.
- Inserted ten incident-service relationships.
- Inserted five synthetic users and their team memberships.
- Registered documents and mapped them to relevant services.

We also created database documentation with a Mermaid ER diagram.

### Python database connection

File:

`src/enterprise_knowledge/database/connection.py`

We use SQLAlchemy and the database URL from environment settings.

Connection was successfully tested using:

`SELECT version()`

Sensitive configuration is stored in `.env`, which is included in `.gitignore`.

---

# 5. Project Folder Structure

Current important structure:

```text
AI_knowledge_engine/
│
├── data/
│   ├── raw/
│   │   └── markdown/
│   │       ├── runbooks/
│   │       ├── incidents/
│   │       ├── policies/
│   │       └── service documentation
│   │
│   └── vectorstore/
│
├── docs/
│   └── database_schema.md
│
├── scripts/
│   ├── test_db_connection.py
│   ├── test_loader.py
│   ├── test_vector_ingestion.py
│   ├── test_qdrant.py
│   └── test_qdrant_retrieval.py
│
├── src/
│   └── enterprise_knowledge/
│       │
│       ├── database/
│       │   └── connection.py
│       │
│       ├── ingestion/
│       │   ├── discovery.py
│       │   ├── registration.py
│       │   ├── relationship_mapping.py
│       │   ├── loader.py
│       │   ├── chunker.py
│       │   └── embedding.py
│       │
│       ├── vectorstore/
│       │   └── qdrant_client.py
│       │
│       └── models/
│           ├── config.py
│           ├── document.py
│           └── chunk.py
│
├── .env
├── .gitignore
└── pyproject.toml
```

Some additional files, such as `__init__.py`, are present in the Python packages.

---

# 6. Document Corpus — Completed

We created 22 Markdown documents.

They contain:

- Company overview.
- Five service documentation files.
- Architecture documentation.
- Service-specific runbooks.
- Common runbooks.
- Incident postmortems.
- Policies.
- README and supporting documentation.

Documents are stored under:

`data/raw/markdown/`

We successfully discovered and registered all 22 documents in PostgreSQL.

We also mapped relevant documents to their associated services.

There are 25 document-service relationship records.

---

# 7. Document Ingestion Pipeline — Completed

We implemented the following stages.

### A. Document discovery

File:

`ingestion/discovery.py`

Responsibilities:

- Discover Markdown files recursively.
- Extract document titles.
- Identify document type.
- Generate storage URI.
- Prepare metadata.

We use `Path.rglob()` for recursive discovery.

### B. Document registration

File:

`ingestion/registration.py`

Responsibilities:

- Generate document IDs.
- Check whether a document already exists.
- Register documents in PostgreSQL.
- Map documents to relevant services.

We use SQL `EXISTS` to check for existing records and `engine.begin()` for transaction management.

### C. Relationship mapping

We created mappings between documents and services.

This allows us to identify which service a document is related to.

### D. Document model

File:

`models/document.py`

```python
from dataclasses import dataclass
from typing import Any

@dataclass
class Document:
    document_id: str
    content: str
    metadata: dict[str, Any]
```

We use dataclasses for internal data structures.

### E. Document loader

File:

`ingestion/loader.py`

Responsibilities:

- Fetch registered document records from PostgreSQL.
- Read original files using `storage_uri`.
- Load content.
- Construct Document objects.
- Load all registered documents.

We use `result.mappings().all()` to access SQLAlchemy results using column names.

Successfully loaded all 22 documents.

---

# 8. Chunking — Completed

File:

`ingestion/chunker.py`

We use:

`RecursiveCharacterTextSplitter`

Current configuration:

```python
chunk_size = 500
chunk_overlap = 100
```

Important: These are character-based settings, not token-based settings.

Separators:

```python
separators=[
    "\n\n",
    "\n",
    " ",
    ""
]
```

The splitter tries to preserve paragraph and line boundaries before splitting into smaller pieces.

### Chunk model

File:

`models/chunk.py`

```python
from dataclasses import dataclass
from typing import Any

@dataclass
class Chunk:
    chunk_id: str
    document_id: str
    content: str
    metadata: dict[str, Any]
```

Chunk IDs follow this format:

`DOC-001-CHUNK-001`

We successfully generated:

**144 chunks from 22 documents.**

We discussed:

- Why chunking is required.
- Why overlap is useful.
- How small chunks can fragment context.
- Why chunk size must eventually be evaluated.
- The possibility of parent-child retrieval in the future.

---

# 9. Embedding Generation — Completed

File:

`ingestion/embedding.py`

We use:

`sentence-transformers/all-MiniLM-L6-v2`

Embedding dimension: 384.

Current implementation:

```python
from sentence_transformers import SentenceTransformer

from enterprise_knowledge.models.chunk import Chunk


class EmbeddingGenerator:

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def generate_embedding(self, text: str) -> list[float]:

        embedding = self.model.encode(text)

        return embedding.tolist()

    def generate_chunk_embeddings(
        self,
        chunks: list[Chunk]
    ) -> list[dict]:

        texts = [chunk.content for chunk in chunks]

        embeddings = self.model.encode(
            texts,
            batch_size=32,
            show_progress_bar=True
        )

        embedded_chunks = []

        for chunk, embedding in zip(chunks, embeddings, strict=True):

            embedded_chunks.append({
                "chunk_id": chunk.chunk_id,
                "document_id": chunk.document_id,
                "content": chunk.content,
                "metadata": chunk.metadata,
                "embedding": embedding.tolist()
            })

        return embedded_chunks
```

### Important concepts learned

- What embeddings represent.
- Why we convert text into vectors.
- Why embedding dimensions must match.
- Why we use the same embedding model for documents and user queries.
- How `encode()` works.
- Why batch processing is useful.
- How `zip()` combines chunks with their corresponding embeddings.
- Why `strict=True` helps detect mismatched counts.
- Why `tolist()` converts NumPy arrays into Python lists.

We successfully generated embeddings for all 144 chunks.

---

# 10. Qdrant Integration — Completed

We installed:

`qdrant-client`

It is included in `pyproject.toml`.

We chose Qdrant local persistent storage because Docker was not installed.

### Qdrant configuration

Storage location:

`data/vectorstore/`

Collection:

`technova_documents`

Vector dimension:

`384`

Distance metric:

`Cosine`

### Current Qdrant module

File:

`src/enterprise_knowledge/vectorstore/qdrant_client.py`

Important implementation concepts:

- QdrantClient.
- Local persistent storage.
- Collection creation.
- VectorParams.
- Distance.COSINE.
- PointStruct.
- Upsert.
- Point IDs.
- Payload.

### Important UUID decision

Our chunk IDs are strings such as:

`DOC-001-CHUNK-001`

Qdrant requires supported point ID formats, so we convert these strings into deterministic UUIDs using:

```python
uuid5(NAMESPACE_URL, item["chunk_id"])
```

We preserve the original chunk ID in the payload:

```python
payload={
    "chunk_id": item["chunk_id"],
    "document_id": item["document_id"],
    "content": item["content"],
    **item["metadata"]
}
```

This allows us to retrieve the original chunk ID even though the Qdrant point ID is a UUID.

### Successful verification

- Collection created.
- 144 vectors stored.
- Point count verified.
- Data stored persistently.

We also discussed an exception appearing during Python shutdown:

`Exception ignored while calling deallocator <function QdrantClient.__del__ ...>`

It appears to be a client cleanup/lifecycle issue after successful operations. It is currently non-blocking. We decided not to spend time fixing it immediately.

A future improvement is to refactor the module-level Qdrant client into a context-managed connection.

---

# 11. Current Learning Position

We have started semantic retrieval.

We understand that:

1. Documents are converted into chunks.
2. Chunks are converted into embeddings.
3. Embeddings are stored in Qdrant.
4. A user question must also be converted into an embedding.
5. We should use the same embedding model for document and query embeddings.

The existing method:

```python
generate_embedding(text)
```

can be reused for both document chunks and user questions because it is a single-text embedding generator.

Example:

```python
# During ingestion
embedding = generate_embedding(document_chunk)

# During retrieval
embedding = generate_embedding(user_question)
```

Both produce 384-dimensional vectors.

**Current stopping point: We have understood query embedding. We have NOT yet implemented similarity search.**

---

# 12. Remaining Development Roadmap

The following stages are planned.

| Stage | Work remaining                            |
| ----- | ----------------------------------------- |
| 1     | Semantic similarity search using Qdrant   |
| 2     | Top-K retrieval and relevance analysis    |
| 3     | Metadata filtering                        |
| 4     | LLM integration                           |
| 5     | Prompt construction and context injection |
| 6     | Grounded answers and citations            |
| 7     | Abstention when evidence is insufficient  |
| 8     | Neo4j knowledge graph                     |
| 9     | Graph-based and multi-hop retrieval       |
| 10    | Hybrid search: vector + keyword           |
| 11    | Reranking                                 |
| 12    | User access control                       |
| 13    | FastAPI backend                           |
| 14    | Evaluation and benchmarking               |
| 15    | Logging, error handling and testing       |
| 16    | Docker and deployment                     |
| 17    | Documentation and interview preparation   |

### Evaluation metrics planned

- Precision@K
- Recall@K
- MRR
- NDCG
- Answer correctness
- Faithfulness / groundedness

We should create an evaluation dataset with representative questions and expected evidence.

---

# 13. Estimated Completion Time

Based on approximately 2–3 focused hours daily:

- Basic working RAG application: 2–3 weeks.
- Strong interview-ready project: 5–7 weeks.
- More production-oriented version: 8–10 weeks.

These are approximate estimates and include learning, implementation and debugging.

---

# 14. Important Development Decisions

1. PostgreSQL is the source of truth for structured data.
2. Original documents are stored separately from PostgreSQL.
3. Qdrant stores chunk vectors and searchable payloads.
4. Neo4j will store the knowledge graph.
5. Document metadata includes `storage_uri`, not hardcoded absolute paths.
6. The project should support incremental ingestion in the future.
7. We should avoid rebuilding embeddings unnecessarily when testing retrieval.
8. We should eventually separate ingestion and retrieval scripts.
9. We will evaluate chunking and retrieval instead of assuming current settings are optimal.
10. We should prioritize understanding and engineering quality over simply completing code.

---

# 15. Instructions for the Next ChatGPT Conversation

Please act as an experienced AI Engineer and my technical mentor.

My objective is to understand how to build a real-world, production-oriented AI application, not just copy code.

Follow these teaching rules:

1. Teach one step at a time.
2. Explain the underlying concept before giving implementation.
3. Explain why we are using a particular library or method.
4. Explain code line by line whenever I ask.
5. Give small practical examples.
6. Use Windows PowerShell commands when required.
7. Do not skip steps or assume I understand something.
8. Do not provide the entire project implementation at once.
9. Wait for my confirmation before moving to the next step.
10. If I encounter an error, help me understand its cause instead of just giving a replacement code snippet.
11. Avoid repeating completed work unless necessary.
12. Keep the implementation aligned with production engineering practices, but introduce complexity gradually.

### Exact next task

Continue from:

**Semantic Search — Qdrant Similarity Search**

First explain:

- What similarity search means.
- What cosine similarity measures.
- How Qdrant compares the query vector with stored vectors.
- What `top_k` means.
- Why we need to retrieve the most relevant chunks.

Then implement the search function step by step.

Do not start Neo4j or LLM integration yet.

---

**Final project status:** PostgreSQL setup, document corpus, ingestion, chunking, embedding generation and Qdrant vector storage are completed. We are currently learning query embedding and are ready to implement semantic similarity search.
