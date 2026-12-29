from enterprise_knowledge.vectorStore.qdrant_client import (
    client,
    COLLECTION_NAME
)

from qdrant_client.models import Filter, FieldCondition, MatchValue


def main():

    # Retrieve chunks belonging to Payment Service (DOC-001)
    results = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=Filter(
            must=[
                FieldCondition(
                    key="document_id",
                    match=MatchValue(value="DOC-003")
                )
            ]
        ),
        limit=100,
        with_payload=True,
        with_vectors=False
    )

    points = results[0]

    # Sort chunks by their chunk index
    points.sort(
        key=lambda point: point.payload["chunk_index"]
    )

    print(f"Total chunks retrieved: {len(points)}")

    for point in points:

        print("\n" + "=" * 80)

        print("Chunk ID:", point.payload["chunk_id"])
        print("Content:")
        print(point.payload["content"])


if __name__ == "__main__":
    main()