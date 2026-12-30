
from enterprise_knowledge.retrieval.sementic_retiever import (
    SemanticRetriever,
)


def test_semantic_retriever():
    retriever = SemanticRetriever()

    results = retriever.retrieve(
        question="Which team owns the Payment service?"
    )

    assert isinstance(results, list)

    for evidence in results:
        print("\nEvidence ID:", evidence.evidence_id)
        print("Document ID:", evidence.document_id)
        print("Chunk ID:", evidence.chunk_id)
        print("Content:", evidence.content)
        print("Score:", evidence.score)

        assert isinstance(evidence.content, str)
        assert evidence.content.strip()
        assert evidence.retrieval_method.value == "semantic"


if __name__ == "__main__":
    test_semantic_retriever()
    print("\nSemantic retriever test completed.")
