from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents
from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator

# Step 1:Load all document
documents=load_all_documents()

# Step 2: Genrate chunk for all documents
chunks=chunk_all_documents(documents)

# Step 3: select the first chunk
first_chunk=chunks[0]

# Step 4: initialize embedding genrator
genrator=EmbeddingGenerator()

# Step 5: Genrat Embeddings
embedding=genrator.genrate_embedding(first_chunk.content)

# Step 6: Display results
print("Chunk ID:", first_chunk.chunk_id)
print("Embedding dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
print("Embedding data type:", type(embedding))