from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents

# Load all registered documents
documents = load_all_documents()

# Generate chunks for all documents
all_chunks = chunk_all_documents(documents)
print("Documents loaded:", len(documents))
print("Unique document IDs in chunks:",
      len(set(chunk.document_id for chunk in all_chunks)))

print("\nDocuments without chunks:")

chunked_ids = {
    chunk.document_id for chunk in all_chunks
}

for document in documents:
    if document.document_id not in chunked_ids:
        print(document.document_id, document.metadata["title"])

print(f"Total documents: {len(documents)}")
print(f"Total chunks generated: {len(all_chunks)}")

# Display chunk distribution per document
print("\nChunk distribution:")

print(all_chunks[0])
for document in documents:

    document_chunks = [
        chunk for chunk in all_chunks
        if chunk.document_id == document.document_id
    ]

    print(
        f"{document.metadata["title"]}: "
        f"{len(document_chunks)} chunks"
    )