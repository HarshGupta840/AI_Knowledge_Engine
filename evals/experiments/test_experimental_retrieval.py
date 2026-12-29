
from enterprise_knowledge.retrieval.vector_Search import (
    search_similar_chunks
)

from enterprise_knowledge.vectorStore.qdrant_client import client


QUESTION = (
    "A payment is rejected because of token validation errors. "
    "What should the Payments Team check?"
)

CONFIGURATIONS = [
    (500, 100),
    (256, 30),
    (512, 50),
    (512, 100),
    (768, 100),
    (1024, 150)
]


try:
    for chunk_size, chunk_overlap in CONFIGURATIONS:

        collection_name = (
            f"experiment_{chunk_size}_{chunk_overlap}"
        )

        print("\n" + "=" * 70)
        print(f"CONFIGURATION: {chunk_size}/{chunk_overlap}")
        print(f"COLLECTION: {collection_name}")
        print("=" * 70)

        results = search_similar_chunks(
            question=QUESTION,
            collection_name=collection_name,
            top_k=5
        )

        for rank, point in enumerate(results, start=1):

            payload = point.payload or {}

            print(f"\nRank: {rank}")
            print(f"Chunk ID: {payload.get('chunk_id')}")
            print(f"Document: {payload.get('document_id')}")
            print(f"Score: {point.score:.4f}")
            print(f"Content: {payload.get('content', '')[:250]}")

finally:
    client.close()
