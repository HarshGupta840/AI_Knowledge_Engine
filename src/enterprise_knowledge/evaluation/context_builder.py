# build the testcase and the eval for the deepeval

from typing import Any
from deepeval.test_case import LLMTestCase



def build_retrieval_test_case(golden_question:dict,retrieved_points:list[Any])->LLMTestCase:
    # 1. Prepare the question and its metadata.
    question_input = f"""
    Category: {golden_question['category']}

    Question: {golden_question['question']}
    """.strip()

    # 2. Prepare the expected evidence.
    expected_evidence = []

    for evidence in golden_question.get("evidence", []):

        expected_evidence.append(
            f"""
Reference Document: {evidence['source_document_id']}
Expected Information: {evidence['statement']}
""".strip()
        )


    expected_output = "\n\n".join(expected_evidence)

    # 3. Prepare the chunks retrieved from Qdrant.
    retrieval_context = []
    for point in retrieved_points:

        payload = point.payload or {}

        context = f"""
Document ID: {payload.get('document_id', 'Unknown')}
Document Title: {payload.get('title', 'Unknown')}
Chunk ID: {payload.get('chunk_id', 'Unknown')}

Content:
{payload.get('content', '')}
""".strip()
        retrieval_context.append(context)


    # 4. Create the DeepEval test case.
    return LLMTestCase(
        input=question_input,

        actual_output=(
            "Retrieval-only evaluation. "
            "No answer generation has been performed."
        ),

        expected_output=expected_output,

        retrieval_context=retrieval_context
    )
