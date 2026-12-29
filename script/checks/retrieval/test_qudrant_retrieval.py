from enterprise_knowledge.vectorStore.qdrant_client import (client,COLLECTION_NAME)

# 7. Retrieve one stored point
records = client.scroll(
    collection_name=COLLECTION_NAME,
    limit=1,
    with_payload=True,
    with_vectors=True
)

points, next_offset = records

if points:
    point = points[0]

    print("\nRetrieved point:")
    print("Qdrant ID:", point.id)
    print("Original chunk ID:", point.payload["chunk_id"])
    print("Document ID:", point.payload["document_id"])
    print("Title:", point.payload["title"])
    print("Content:", point.payload["content"][:200])
    print("Vector dimensions:", len(point.vector))
    print("\n")
    print(point)