
from enterprise_knowledge.retrieval.retriever import Retriever
from enterprise_knowledge.retrieval.schema import (
    Evidence,
    EvidenceSourceType,
    RetrievalMethod,
)
from enterprise_knowledge.retrieval.vector_Search import (
    search_similar_chunks,
)
from enterprise_knowledge.models.config import settings


class SemanticRetriever(Retriever):
    """
    Semantic retrieval implementation using Qdrant.
    """

    def __init__(
        self,
        collection_name: str | None = None,
    ):
        self.collection_name = (
            settings.COLLECTION_NAME
            if collection_name is None
            else collection_name
        )

    def retrieve(
        self,
        question: str,
        top_k: int | None = None,
    ) -> list[Evidence]:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        retrieved_points = search_similar_chunks(
            question=question.strip(),
            collection_name=self.collection_name,
            top_k=top_k,
        )

        evidence_items = []

        for point in retrieved_points:

            payload = point.payload or {}

            content = payload.get("content", "")

            if not content or not content.strip():
                continue

            document_id = payload.get("document_id")
            chunk_id = payload.get("chunk_id")

            evidence = Evidence(
                evidence_id=chunk_id or str(point.id),
                content=content,
                source_type=EvidenceSourceType.DOCUMENT_CHUNK,
                source_id=document_id or str(point.id),
                source_title=payload.get("title"),
                document_id=document_id,
                chunk_id=chunk_id,
                retrieval_method=RetrievalMethod.SEMANTIC,
                score=point.score,
                metadata={
                    key: value
                    for key, value in payload.items()
                    if key not in {
                        "content",
                        "document_id",
                        "chunk_id",
                        "title",
                    }
                },
            )

            evidence_items.append(evidence)

        return evidence_items
