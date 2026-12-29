from enterprise_knowledge.ingestion.loader import load_all_documents

documents = load_all_documents()

print(f"Total documents loaded: {len(documents)}")

for document in documents:
    print(
        f"{document.document_id} | "
        f"{document.metadata['title']} | "
        f"{len(document.content)} characters"
    )