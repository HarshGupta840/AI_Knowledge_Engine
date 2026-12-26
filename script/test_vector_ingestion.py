from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents
from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator

from enterprise_knowledge.vectorStore.qdrant_client import (
    client,
    COLLECTION_NAME,
    create_collection,
    store_embeddings
)


try:
    # 1. Load documents
    documents = load_all_documents()

    # 2. Generate chunks
    chunks = chunk_all_documents(documents)

    print("Total documents:", len(documents))
    print("Total chunks:", len(chunks))

    # 3. Generate embeddings
    embedding_generator = EmbeddingGenerator()

    embedded_chunks = embedding_generator.genrate_Chunk_embedding(
        chunks
    )

    print("Total embedded chunks:", len(embedded_chunks))

    # 4. Create collection
    create_collection()

    # 5. Store embeddings
    store_embeddings(embedded_chunks)

    # 6. Verify storage
    collection_info = client.get_collection(COLLECTION_NAME)

    print("\nQdrant verification:")
    print("Collection:", COLLECTION_NAME)
    print("Stored points:", collection_info.points_count)

finally:
    client.close()


