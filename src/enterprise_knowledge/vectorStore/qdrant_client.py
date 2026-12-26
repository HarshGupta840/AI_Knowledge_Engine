from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

PROJECT_ROOT=Path(__file__).resolve().parents[3]

VECTORSTORE_PATH=PROJECT_ROOT/"data"/"vectorstore"

client=QdrantClient(
    path=str(VECTORSTORE_PATH)
)

COLLECTION_NAME = "enterprise_documents"
def create_collection():
    if client.collection_exists(COLLECTION_NAME):
        print("collection already exist")
        return
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )
    print("collection created successfully")




from qdrant_client.models import PointStruct


def store_embedding(embedding_chunk:list[dict]):
    points=[]
    