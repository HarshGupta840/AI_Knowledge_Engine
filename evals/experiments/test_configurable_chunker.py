
from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents


documents = load_all_documents()

configurations = [
    (500, 100),
    (256, 30),
    (512, 50),
]

for chunk_size, chunk_overlap in configurations:

    chunks = chunk_all_documents(
        documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    print("\n" + "=" * 50)
    print(f"CHUNK SIZE: {chunk_size}")
    print(f"CHUNK OVERLAP: {chunk_overlap}")
    print(f"TOTAL CHUNKS: {len(chunks)}")

    if chunks:
        print("SAMPLE CHUNK ID:", chunks[0].chunk_id)
        print("SAMPLE METADATA:", chunks[0].metadata)
