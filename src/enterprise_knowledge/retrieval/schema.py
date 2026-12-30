
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class EvidenceSourceType(str, Enum):
    DOCUMENT_CHUNK = "document_chunk"
    DATABASE_RECORD = "database_record"
    RELATIONSHIP = "relationship"


class RetrievalMethod(str, Enum):
    SEMANTIC = "semantic"
    KEYWORD = "keyword"
    GRAPH = "graph"
    HYBRID = "hybrid"


class Evidence(BaseModel):
    evidence_id: str

    content: str = Field(min_length=1)

    source_type: EvidenceSourceType
    source_id: str
    source_title: str | None = None

    document_id: str | None = None
    chunk_id: str | None = None

    retrieval_method: RetrievalMethod

    score: float | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)
