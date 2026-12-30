
from pydantic import BaseModel

from enterprise_knowledge.retrieval.schema import Evidence


class RAGResponse(BaseModel):
    question: str
    answer: str
    evidence: list[Evidence]
    context: str
