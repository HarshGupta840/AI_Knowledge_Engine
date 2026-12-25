from enterprise_knowledge.ingestion.registration import document_exists

path = "data/raw/markdown/service_docs/payment_service.md"

result = document_exists(path)

if result:
    print("Document already registered!")
else:
    print("New document. Registration required.")