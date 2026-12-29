
from enterprise_knowledge.ingestion.registration import register_document

metadata = {
    "title": "Payment Service",
    "document_type": "MARKDOWN",
    "storage_uri": "data/raw/markdown/service_docs/payment_service.md",
    "access_level": "INTERNAL"
}

document_id = register_document(metadata)

print("Returned Document ID:", document_id)
