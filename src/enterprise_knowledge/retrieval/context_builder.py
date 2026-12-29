
from typing import Any


def build_context(
    question: str,
    retrieved_points: list
) -> dict[str, Any]:
    """
    Build structured context from retrieved Qdrant points.

    Args:
        question: Original user question.
        retrieved_points: Points returned by Qdrant.

    Returns:
        Dictionary containing the question and formatted evidence.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_points:
        return {
            "question": question.strip(),
            "evidence": [],
            "context": "No relevant evidence was retrieved."
        }

    evidence = []

    for index, point in enumerate(retrieved_points, start=1):

        payload = point.payload or {}

        item = {
            "source_number": index,
            "document_id": payload.get("document_id", "Unknown"),
            "document_title": payload.get("title", "Unknown"),
            "chunk_id": payload.get("chunk_id", "Unknown"),
            "content": payload.get("content", ""),
            "score": point.score
        }

        evidence.append(item)

    context_parts = []

    for item in evidence:

        formatted_evidence = f"""
[Source {item['source_number']}]
Document ID: {item['document_id']}
Document Title: {item['document_title']}
Chunk ID: {item['chunk_id']}
Similarity Score: {item['score']:.4f}

Content:
{item['content']}
""".strip()

        context_parts.append(formatted_evidence)

    context = "\n\n".join(context_parts)

    return {
        "question": question.strip(),
        "evidence": evidence,
        "context": context
    }
