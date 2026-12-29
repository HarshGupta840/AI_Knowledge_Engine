
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct


PROJECT_ROOT = Path(__file__).resolve().parents[3]

VECTORSTORE_PATH = PROJECT_ROOT / "data" / "vectorstore"

COLLECTION_NAME = "enterprise_documents"

VECTOR_SIZE = 384


client = QdrantClient(path=str(VECTORSTORE_PATH))


def create_collection(
    collection_name: str = COLLECTION_NAME
):
    """Create a collection if it does not already exist."""

    if client.collection_exists(collection_name):
        print(f"Collection '{collection_name}' already exists.")
        return

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=VECTOR_SIZE,
            distance=Distance.COSINE
        )
    )

    print(f"Collection '{collection_name}' created.")


def get_experiment_collection_name(
    chunk_size: int,
    chunk_overlap: int
) -> str:
    """Generate a unique collection name for a chunking configuration."""

    return f"experiment_{chunk_size}_{chunk_overlap}"


def recreate_experiment_collection(
    chunk_size: int,
    chunk_overlap: int
) -> str:
    """
    Recreate an experiment collection from scratch.

    This removes old experiment data so repeated runs
    always start with a clean collection.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size."
        )

    collection_name = get_experiment_collection_name(
        chunk_size,
        chunk_overlap
    )

    if client.collection_exists(collection_name):
        client.delete_collection(collection_name)
        print(f"Deleted existing collection: {collection_name}")

    create_collection(collection_name)

    return collection_name


def store_embeddings(
    embedded_chunks: list[dict],
    collection_name: str = COLLECTION_NAME
):
    """Store chunk embeddings in the specified Qdrant collection."""

    if not client.collection_exists(collection_name):
        raise ValueError(
            f"Collection '{collection_name}' does not exist."
        )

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
        collection_name=collection_name,
        points=points
    )

    print(
        f"Stored {len(points)} points in '{collection_name}'."
    )
