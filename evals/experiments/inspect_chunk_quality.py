
from enterprise_knowledge.ingestion.loader import load_all_documents
from enterprise_knowledge.ingestion.chunker import chunk_all_documents


def inspect_document_chunks(document_id):

    documents = load_all_documents()

    # Find the requested document
    document = next(
        (
            doc for doc in documents
            if doc.document_id == document_id
        ),
        None
    )

    if document is None:
        print(f"Document {document_id} not found.")
        return

    # Generate chunks using production chunking configuration
    chunks = chunk_all_documents([document])

    print("\n" + "=" * 100)
    print("DOCUMENT:", document.metadata.get("title"))
    print("DOCUMENT ID:", document.document_id)
    print("TOTAL CHUNKS:", len(chunks))
    print("=" * 100)

    for chunk in chunks:

        print("\n" + "-" * 100)
        print("CHUNK ID:", chunk.chunk_id)
        print("LENGTH:", len(chunk.content))
        print("-" * 100)

        print(chunk.content)


def main():


    inspect_document_chunks("DOC-003")


if __name__ == "__main__":
    main()
