from enterprise_knowledge.vectorstore.qdrant_client import (
    recreate_experiment_collection,
    client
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

        collection_name = recreate_experiment_collection(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        collection_info = client.get_collection(collection_name)

        print(
            f"{collection_name}: "
            f"points={collection_info.points_count}"
        )

    print("\nAll experiment collections are ready.")

finally:
    client.close()