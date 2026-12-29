from enterprise_knowledge.retrieval.vector_Search import (
    search_similar_chunks
)

from enterprise_knowledge.vectorStore.qdrant_client import client


def main():

    question = "How should payment processing latency be investigated?"

    results = search_similar_chunks(question)

    print("\nUSER QUESTION:")
    print(question)

    print("\nRETRIEVED CHUNKS:")

    for index, point in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("-" * 60)

        print("Chunk ID:", point.payload.get("chunk_id"))
        print("Document ID:", point.payload.get("document_id"))
        print("Similarity Score:", point.score)
        print("Complete Payload:", point.payload)


if __name__ == "__main__":
    try:
        main()
    finally:
        client.close()