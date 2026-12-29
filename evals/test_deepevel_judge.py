from enterprise_knowledge.models.config import settings
from deepeval.models import OpenRouterModel

judge=OpenRouterModel(
    model=settings.OPENROUTER_MODEL_NAME,
    api_key=settings.OPENROUTER_API_KEY
)

response = judge.generate(
    "Reply with exactly: OPENROUTER_CONNECTED"
)

print("Judge response:", response)