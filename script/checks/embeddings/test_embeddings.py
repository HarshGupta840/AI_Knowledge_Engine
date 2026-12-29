from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents
from enterprise_knowledge.ingestion.embedding import EmbeddingGenerator
from pathlib import Path
import json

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




#saving the genrated chunks in the josn file so that test cases can be genrated

PROJECT_PATH=Path(__file__).resolve().parents[3]

filepath=PROJECT_PATH/"data"/"evaluation"/"chunk_document.json"
print(type(chunks))
print(first_chunk)

with open(filepath,"w",encoding='utf-8')  as file:
   json.dump(chunks, file, default=vars, indent=4, ensure_ascii=False)

