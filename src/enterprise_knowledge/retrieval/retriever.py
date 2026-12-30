
from abc import ABC, abstractmethod

from enterprise_knowledge.retrieval.schema import Evidence


class Retriever(ABC):
    """
    Base interface for all retrieval implementations.
    """

    @abstractmethod
    def retrieve(
        self,
        question: str,
        top_k: int | None = None,
    ) -> list[Evidence]:
        """
        Retrieve relevant evidence for a given question.

        Args:
            question: User's question.
            top_k: Maximum number of evidence items to retrieve.
                   If None, the implementation uses its configured default.

        Returns:
            A list of normalized Evidence objects.
        """
        pass
