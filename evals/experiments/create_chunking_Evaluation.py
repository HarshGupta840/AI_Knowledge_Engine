
from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents
from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator

from enterprise_knowledge.vectorStore.qdrant_client import (
    client,
    recreate_experiment_collection,
    store_embeddings
)


CONFIGURATIONS = [
    (500, 100),
    (256, 30),
    (512, 50),
    (512, 100),
    (768, 100),
    (1024, 150)
]


def run_experiment_ingestion():

    print("\nLoading documents...")

    documents = load_all_documents()

    print(f"Loaded {len(documents)} documents.")

    print("\nInitializing embedding model...")

    embedding_generator = EmbeddingGenerator()

    experiment_results = []

    for chunk_size, chunk_overlap in CONFIGURATIONS:

        print("\n" + "=" * 60)
        print(f"EXPERIMENT: {chunk_size}/{chunk_overlap}")
        print("=" * 60)

        # Step 1: Create a clean experiment collection

        collection_name = recreate_experiment_collection(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        # Step 2: Generate chunks

        print("\nGenerating chunks...")

        chunks = chunk_all_documents(
            documents=documents,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        print(f"Generated chunks: {len(chunks)}")

        # Step 3: Generate embeddings

        print("\nGenerating embeddings...")

        embedded_chunks = embedding_generator.genrate_Chunk_embedding(
            chunks
        )

        print(f"Generated embeddings: {len(embedded_chunks)}")

        # Step 4: Store embeddings in Qdrant

        print("\nStoring embeddings in Qdrant...")

        store_embeddings(
            embedded_chunks=embedded_chunks,
            collection_name=collection_name
        )

        # Step 5: Verify stored points

        stored_count = client.count(
            collection_name=collection_name,
            exact=True
        ).count

        expected_count = len(chunks)

        print("\nVerification:")
        print(f"Expected points: {expected_count}")
        print(f"Stored points:   {stored_count}")

        if stored_count != expected_count:
            raise RuntimeError(
                f"Point count mismatch in {collection_name}: "
                f"expected {expected_count}, got {stored_count}"
            )

        print("Experiment ingestion successful.")

        experiment_results.append({
            "chunk_size": chunk_size,
            "chunk_overlap": chunk_overlap,
            "collection_name": collection_name,
            "total_chunks": len(chunks),
            "total_embeddings": len(embedded_chunks),
            "stored_points": stored_count,
            "status": "success"
        })

    print("\n" + "=" * 60)
    print("ALL EXPERIMENTS COMPLETED")
    print("=" * 60)

    for result in experiment_results:
        print(
            f"{result['collection_name']}: "
            f"{result['stored_points']} points | "
            f"{result['status']}"
        )


if __name__ == "__main__":

    try:
        run_experiment_ingestion()

    finally:
        client.close()
