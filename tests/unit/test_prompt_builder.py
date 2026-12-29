
from enterprise_knowledge.prompts.prompt_builder import build_rag_prompt


def test_prompt_builder():

    # Simulated output from the Context Builder.
    context_data = {
        "question": "Why are payment requests failing?",
        "evidence": [
            {
                "source_number": 1,
                "document_id": "DOC-019",
                "document_title": "Authentication Service",
                "chunk_id": "DOC-019-CHUNK-003",
                "content": "The Authentication Service validates tokens.",
                "score": 0.89
            }
        ],
        "context": """
[Source 1]
Document ID: DOC-019
Document Title: Authentication Service
Chunk ID: DOC-019-CHUNK-003

Content:
The Authentication Service validates tokens.
"""
    }

    # Build the prompt template.
    prompt = build_rag_prompt(context_data)

    # Populate the prompt placeholders.
    formatted_prompt = prompt.invoke(context_data)

    # Convert messages into readable text for inspection.
    messages = formatted_prompt.messages

    assert len(messages) == 2

    system_message = messages[0].content
    human_message = messages[1].content

    # Verify system instructions.
    assert "Do not invent facts" in system_message
    assert "citation" in system_message.lower()

    # Verify question and context.
    assert "Why are payment requests failing?" in human_message
    assert "DOC-019-CHUNK-003" in human_message
    assert "The Authentication Service validates tokens." in human_message

    print("\nSYSTEM MESSAGE:")
    print(system_message)

    print("\nHUMAN MESSAGE:")
    print(human_message)

    print("\nPrompt Builder unit test passed!")


if __name__ == "__main__":
    test_prompt_builder()
