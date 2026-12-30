
from enterprise_knowledge.retrieval.retriever import Retriever
from enterprise_knowledge.retrieval.sementic_retiever import SemanticRetriever
from enterprise_knowledge.retrieval.context_builder import build_context

from enterprise_knowledge.llm.llm_client import LLMClient
from enterprise_knowledge.rag.generation import RAGGenerator
from enterprise_knowledge.rag.schemas import RAGResponse


class RAGPipeline:
    """
    Coordinates retrieval, context construction and generation.
    """

    def __init__(
        self,
        retriever: Retriever | None = None,
        generator: RAGGenerator | None = None,
    ):
        # Initialize retriever if one was not provided.
        self.retriever = retriever or SemanticRetriever()

        # Initialize generator if one was not provided.
        if generator is None:
            llm_client = LLMClient()
            generator = RAGGenerator(llm_client)

        self.generator = generator

    def run(
        self,
        question: str,
        top_k: int | None = None,
    ) -> RAGResponse:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        if top_k is not None and top_k <= 0:
            raise ValueError("top_k must be greater than zero.")

        question = question.strip()

        # Step 1: Retrieve evidence.
        evidence_items = self.retriever.retrieve(
            question=question,
            top_k=top_k,
        )

        # Step 2: Build context.
        context_data = build_context(
            question=question,
            evidence_items=evidence_items,
        )

        # Step 3: Generate answer.
        answer = self.generator.generate(context_data)

        # Step 4: Return structured response.
        return RAGResponse(
            question=question,
            answer=answer,
            evidence=evidence_items,
            context=context_data["context"],
        )
