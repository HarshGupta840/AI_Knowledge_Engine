
from enterprise_knowledge.llm.llm_client import LLMClient
from enterprise_knowledge.prompts.prompt_builder import build_rag_prompt


class RAGGenerator:
    """
    Generates answers using retrieved context and an LLM.
    """

    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def generate(self, context_data: dict) -> str:
        """
        Build a RAG prompt and generate an answer.
        """

        prompt = build_rag_prompt(context_data)

        chain = prompt | self.llm_client.llm

        response = chain.invoke(context_data)

        return response.content
