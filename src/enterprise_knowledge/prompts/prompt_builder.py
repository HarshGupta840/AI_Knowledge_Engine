
from langchain_core.prompts import ChatPromptTemplate


SYSTEM_PROMPT = """
You are TechNova's Enterprise Knowledge Assistant.

Your responsibility is to answer questions using the
enterprise documentation provided in the context.

Follow these rules carefully:

1. Use only the information available in the retrieved context.
2. Do not invent facts or make unsupported assumptions.
3. If the context does not contain sufficient information,
   clearly state that you cannot answer the question
   based on the available documentation.
4. Every factual claim must have a citation.
5. Use the source numbers provided in the context for citations.
6. Never create or modify document IDs, chunk IDs, or source numbers.
7. If multiple sources support an answer, cite the relevant sources.
8. If sources contain conflicting information, explain the conflict
   and identify the relevant sources.

Response format:

Answer:
Provide a clear and direct answer.

Sources:
List the source numbers and their corresponding document IDs
and chunk IDs that support the answer.
"""


def build_rag_prompt(context_data: dict) -> ChatPromptTemplate:
    """
    Build a RAG prompt using the structured context.

    Args:
        context_data: Output returned by build_context().

    Returns:
        A LangChain ChatPromptTemplate.
    """

    if not context_data:
        raise ValueError("Context data cannot be empty.")

    question = context_data.get("question")
    context = context_data.get("context")

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not context or not context.strip():
        raise ValueError("Context cannot be empty.")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            (
                "human",
                """
Retrieved Context:

{context}

User Question:

{question}

Answer the question using the retrieved context
and follow all system instructions.
"""
            )
        ]
    )

    return prompt
