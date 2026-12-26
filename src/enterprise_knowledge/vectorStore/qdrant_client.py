
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)


PROJECT_ROOT = Path(__file__).resolve().parents[3]

VECTORSTORE_PATH = PROJECT_ROOT / "data" / "vectorstore"

COLLECTION_NAME = "enterprise_documents"


client = QdrantClient(
    path=str(VECTORSTORE_PATH)
)


def create_collection():

    if client.collection_exists(COLLECTION_NAME):
        print("Collection already exists.")
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

    print("Collection created successfully.")


def store_embeddings(embedded_chunks: list[dict]):

    points = []

    for item in embedded_chunks:

        point_id = str(
            uuid5(NAMESPACE_URL, item["chunk_id"])
        )

        point = PointStruct(
            id=point_id,
            vector=item["embedding"],
            payload={
                "chunk_id": item["chunk_id"],
                "document_id": item["document_id"],
                "content": item["content"],
                **item["metadata"]
            }
        )

        points.append(point)

    if not points:
        print("No embeddings to store.")
        return

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(
        f"Successfully stored {len(points)} points in Qdrant."
    )
