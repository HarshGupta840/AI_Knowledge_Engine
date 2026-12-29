from enterprise_knowledge.ingestion.registration import register_document
from enterprise_knowledge.ingestion.discover import discover_documents


def bulk_register_documents():
    """Discover and register all Markdown documents in the specified directory."""
    documents = discover_documents()
    print(f"Discovered {len(documents)} documents for registration.")
    registercount=0
    skipcount=0

    for metadata in documents:
        document_id = register_document(metadata)
        if(document_id is not None):
            registercount+=1
        else:
            skipcount+=1
    # Step 3: Display summary
    print("\nBulk Registration Summary")
    print("-------------------------")
    print(f"Total discovered: {len(documents)}")
    print(f"Successfully registered: {registercount}")
    print(f"Skipped: {skipcount}")

if __name__ == "__main__":
    bulk_register_documents()