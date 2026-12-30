
from deepeval.metrics import (
    AnswerRelevancyMetric,
    FaithfulnessMetric,
    GEval,
)
from deepeval.models import DeepEvalBaseLLM
from deepeval.test_case import LLMTestCaseParams

from langchain_openrouter import ChatOpenRouter

from enterprise_knowledge.models.config import settings


class OpenRouterDeepEvalModel(DeepEvalBaseLLM):
    """
    Custom DeepEval model using LangChain's OpenRouter integration.
    """

    def __init__(self):
        self.model = ChatOpenRouter(
            model=settings.OPENROUTER_MODEL_NAME,
            api_key=settings.OPENROUTER_API_KEY,
            temperature=0,
        )

    def load_model(self):
        return self.model

    def generate(self, prompt: str) -> str:
        response = self.model.invoke(prompt)
        return response.content

    async def a_generate(self, prompt: str) -> str:
        return self.generate(prompt)

    def get_model_name(self) -> str:
        return f"OpenRouter: {settings.OPENROUTER_MODEL_NAME}"


def get_generation_metrics(model: DeepEvalBaseLLM):
    """
    Configure DeepEval metrics for generation evaluation.
    """

    faithfulness = FaithfulnessMetric(
        threshold=0.7,
        model=model,
        include_reason=True,
    )

    answer_relevancy = AnswerRelevancyMetric(
        threshold=0.7,
        model=model,
        include_reason=True,
    )

    evidence_coverage = GEval(
        name="Evidence Coverage",
        criteria=(
            "Evaluate whether the actual output covers the important "
            "facts from the retrieval context that are necessary to "
            "answer the input question. Allow natural paraphrasing. "
            "Do not require verbatim reproduction. Penalize omission "
            "of important relevant facts and unsupported additions."
        ),
        evaluation_params=[
            LLMTestCaseParams.INPUT,
            LLMTestCaseParams.ACTUAL_OUTPUT,
            LLMTestCaseParams.RETRIEVAL_CONTEXT,
        ],
        threshold=0.7,
        model=model,
    )

    return [
        faithfulness,
        answer_relevancy,
        evidence_coverage,
    ]
