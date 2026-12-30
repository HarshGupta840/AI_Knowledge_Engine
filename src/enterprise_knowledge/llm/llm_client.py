
from langchain_openrouter import ChatOpenRouter

from enterprise_knowledge.models.config import settings


class LLMClient:
    """
    Initializes and exposes the configured language model.
    """

    def __init__(self):
        if not settings.OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY is not configured.")

        if not settings.OPENROUTER_MODEL_NAME:
            raise ValueError("OPENROUTER_MODEL_NAME is not configured.")

        self._llm = ChatOpenRouter(
            model=settings.OPENROUTER_MODEL_NAME,
            api_key=settings.OPENROUTER_API_KEY,
            temperature=0,
        )

    @property
    def llm(self):
        """
        Return the underlying LangChain chat model.
        """
        return self._llm

    def generate(self, prompt: str) -> str:
        """
        Generate a response from a plain-text prompt.
        """
        response = self._llm.invoke(prompt)
        return response.content
