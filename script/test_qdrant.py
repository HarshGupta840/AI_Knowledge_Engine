from enterprise_knowledge.vectorStore.qdrant_client import (
    client,
    COLLECTION_NAME,
    create_collection
)

try:
    # Create collection
    create_collection()

    # Verify collection
    collection_info = client.get_collection(COLLECTION_NAME)

    print("\nCollection information:")
    print("Collection name:", COLLECTION_NAME)
    print("Vector dimensions:", collection_info.config.params.vectors.size)
    print("Distance metric:", collection_info.config.params.vectors.distance)
    print("Number of points:", collection_info.points_count)

finally:
    client.close()