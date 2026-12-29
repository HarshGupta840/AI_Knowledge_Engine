from enterprise_knowledge.retrieval.vector_Search import search_similar_chunks
from enterprise_knowledge.models.config import settings
from enterprise_knowledge.vectorStore.qdrant_client import client


def main():

    question = "What should the Payments Team check when payment requests fail because of authentication token validation?"

    print("=" * 60)
    print("RETRIEVAL TEST")
    print("=" * 60)

    print(f"Active collection: {settings.COLLECTION_NAME}")
    print(f"Top K: {settings.TOP_K}")

    # Verify that the configured collection exists.
    if not client.collection_exists(settings.COLLECTION_NAME):
        raise ValueError(
            f"Collection '{settings.COLLECTION_NAME}' does not exist."
        )

    # Perform semantic retrieval.
    results = search_similar_chunks(question)

    print(f"\nQuestion: {question}")
    print(f"\nRetrieved chunks: {len(results)}")

    for index, point in enumerate(results, start=1):

        payload = point.payload or {}

        print("\n" + "-" * 60)
        print(f"Result: {index}")
        print(f"Score: {point.score:.4f}")
        print(f"Document ID: {payload.get('document_id')}")
        print(f"Chunk ID: {payload.get('chunk_id')}")
        print(f"Title: {payload.get('title', 'Unknown')}")
        print(f"Content:\n{payload.get('content', '')[:400]}")


if __name__ == "__main__":
    main()