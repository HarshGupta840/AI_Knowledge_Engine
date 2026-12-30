
from enterprise_knowledge.retrieval.schema import (
    Evidence,
    EvidenceSourceType,
    RetrievalMethod,
)

from enterprise_knowledge.retrieval.context_builder import build_context


def test_context_builder():

    evidence_items = [
        Evidence(
            evidence_id="DOC-001-CHUNK-001",
            content="The Payment service is owned by the Finance Platform team.",
            source_type=EvidenceSourceType.DOCUMENT_CHUNK,
            source_id="DOC-001",
            source_title="Payment Service Documentation",
            document_id="DOC-001",
            chunk_id="DOC-001-CHUNK-001",
            retrieval_method=RetrievalMethod.SEMANTIC,
            score=0.89,
        )
    ]

    result = build_context(
        question="Which team owns the Payment service?",
        evidence_items=evidence_items,
    )

    assert result["question"] == "Which team owns the Payment service?"
    assert len(result["evidence"]) == 1
    assert "[Source 1]" in result["context"]
    assert "DOC-001" in result["context"]
    assert "Finance Platform team" in result["context"]

    print(result["context"])


if __name__ == "__main__":
    test_context_builder()
    print("\nContext builder test completed.")
