
from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator

from enterprise_knowledge.vectorStore.qdrant_client import (
    client,
    COLLECTION_NAME
)

from enterprise_knowledge.models.config import settings


embedding_generator = EmbeddingGenerator()


def search_similar_chunks(
    question: str,
    collection_name: str = COLLECTION_NAME,
    top_k: int | None = None
):
    """
    Retrieve semantically similar chunks from a Qdrant collection.

    Args:
        question: User's query.
        collection_name: Qdrant collection to search.
        top_k: Number of chunks to retrieve.

    Returns:
        Retrieved Qdrant points.
    """

    if not client.collection_exists(collection_name):
        raise ValueError(
            f"Collection '{collection_name}' does not exist."
        )

    effective_top_k = (
        settings.TOP_K if top_k is None else top_k
    )

    if effective_top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    query_vector = embedding_generator.genrate_embedding(question)

    search_results = client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=effective_top_k,
        with_payload=True
    )

    return search_results.points
