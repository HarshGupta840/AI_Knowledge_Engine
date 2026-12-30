
from enterprise_knowledge.rag.rag_pipeline import RAGPipeline
from enterprise_knowledge.models.config import settings

def main():

    # Initialize the complete pipeline
    pipeline = RAGPipeline()

    # Ask a question
    question = "Which team owns the Payment service?"

    response = pipeline.run(
        question=question,
        top_k=settings.TOP_K,
    )

    # Display the answer
    print("\n========== QUESTION ==========")
    print(response.question)

    print("\n========== ANSWER ==========")
    print(response.answer)

    # Display retrieved evidence
    print("\n========== RETRIEVED EVIDENCE ==========")

    for index, item in enumerate(response.evidence, start=1):
        print(f"\nEvidence {index}")
        print(f"Evidence ID: {item.evidence_id}")
        print(f"Source: {item.source_title}")
        print(f"Document ID: {item.document_id}")
        print(f"Chunk ID: {item.chunk_id}")
        print(f"Score: {item.score}")
        print(f"Content: {item.content}")

    print("\n========== GENERATED CONTEXT ==========")
    print(response.context)


if __name__ == "__main__":
    main()
