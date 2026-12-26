from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator
from enterprise_knowledge.vectorStore.qdrant_client import (client,COLLECTION_NAME)
from enterprise_knowledge.models.config import settings

embedding_generator=EmbeddingGenerator()



def search_similar_chunks(question: str):

    # Step 1: Convert user question into an embedding
    query_vector = embedding_generator.genrate_embedding(question)

    # Step 2: Search for similar vectors in Qdrant
    search_results=client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=settings.TOP_K,
        with_payload=True
    )

    # Step 3: Return matching points
    return search_results.points