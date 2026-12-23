from enterprise_knowledge.models.config import settings
print("Model:", settings.MODEL_NAME)
print("Debug:", settings.DEBUG)
print("Chunk size:", settings.CHUNK_SIZE)
print("Chunk overlap:", settings.CHUNK_OVERLAP)
print("Top K:", settings.TOP_K)
print("API key configured:", bool(settings.API_KEY))