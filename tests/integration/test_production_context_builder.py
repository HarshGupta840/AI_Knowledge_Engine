
from enterprise_knowledge.retrieval.vector_Search import search_similar_chunks
from enterprise_knowledge.retrieval.context_builder import build_context

from enterprise_knowledge.models.config import settings


def test_production_context_builder():

    question = (
        "What should the Payments Team check when payment "
        "requests fail because of authentication token validation?"
    )

    print("\n" + "=" * 65)
    print("PRODUCTION CONTEXT BUILDER INTEGRATION TEST")
    print("=" * 65)

    # Step 1: Retrieve chunks from the configured Qdrant collection.
    print(f"\nCollection: {settings.COLLECTION_NAME}")
    print(f"Top K: {settings.TOP_K}")

    retrieved_points = search_similar_chunks(question)

    print(f"\nRetrieved chunks: {len(retrieved_points)}")

    # Step 2: Build context from retrieved chunks.
    result = build_context(
        question=question,
        retrieved_points=retrieved_points
    )

    # Step 3: Validate the result.
    assert result["question"] == question
    assert isinstance(result["evidence"], list)
    assert isinstance(result["context"], str)

    for item in result["evidence"]:
        assert item["document_id"] != "Unknown"
        assert item["chunk_id"] != "Unknown"
        assert item["content"].strip()

    assert len(result["evidence"]) == len(retrieved_points)

    # Step 4: Display formatted context.
    print("\nFORMATTED CONTEXT:")
    print(result["context"])

    print("\nINTEGRATION TEST PASSED!")


if __name__ == "__main__":
    test_production_context_builder()
