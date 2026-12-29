from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents
from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator

documents = load_all_documents()

chunks = chunk_all_documents(documents)

embedding_generator = EmbeddingGenerator()

embedded_chunks = embedding_generator.genrate_Chunk_embedding(chunks)

print("Total chunks:", len(chunks))
print("Total embedded chunks:", len(embedded_chunks))

print(
    "First chunk ID:",
    embedded_chunks[0]["chunk_id"]
)

print(
    "Embedding dimensions:",
    len(embedded_chunks[0]["embedding"])
)

print(
    "All dimensions correct:",
    all(len(item["embedding"]) == 384 for item in embedded_chunks)
)