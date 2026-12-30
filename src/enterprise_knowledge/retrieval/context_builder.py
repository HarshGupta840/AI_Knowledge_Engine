
from typing import Any

from enterprise_knowledge.retrieval.schema import Evidence


def build_context(
    question: str,
    evidence_items: list[Evidence],
) -> dict[str, Any]:
    """
    Build structured context from normalized evidence.

    Args:
        question: Original user question.
        evidence_items: Normalized evidence returned by a retriever.

    Returns:
        Dictionary containing the question and formatted evidence.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not evidence_items:
        return {
            "question": question.strip(),
            "evidence": [],
            "context": "No relevant evidence was retrieved.",
        }

    evidence = []

    for index, item in enumerate(evidence_items, start=1):

        evidence_data = {
            "source_number": index,
            "evidence_id": item.evidence_id,
            "source_type": item.source_type.value,
            "source_id": item.source_id,
            "source_title": item.source_title or "Unknown",
            "document_id": item.document_id or "Unknown",
            "chunk_id": item.chunk_id or "Unknown",
            "retrieval_method": item.retrieval_method.value,
            "score": item.score,
            "content": item.content,
            "metadata": item.metadata,
        }

        evidence.append(evidence_data)

    context_parts = []

    for item in evidence:

        score_text = (
            f"{item['score']:.4f}"
            if item["score"] is not None
            else "Not available"
        )

        formatted_evidence = f"""
[Source {item['source_number']}]
Evidence ID: {item['evidence_id']}
Source Type: {item['source_type']}
Source ID: {item['source_id']}
Source Title: {item['source_title']}
Document ID: {item['document_id']}
Chunk ID: {item['chunk_id']}
Retrieval Method: {item['retrieval_method']}
Retrieval Score: {score_text}

Content:
{item['content']}
""".strip()

        context_parts.append(formatted_evidence)

    context = "\n\n".join(context_parts)

    return {
        "question": question.strip(),
        "evidence": evidence,
        "context": context,
    }
