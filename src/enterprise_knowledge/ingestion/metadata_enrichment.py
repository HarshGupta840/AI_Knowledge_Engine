from sqlalchemy import text
from collections import defaultdict

from enterprise_knowledge.database.connection import engine
from enterprise_knowledge.vectorStore.qdrant_client import (client,COLLECTION_NAME)
from qdrant_client.models import Filter,FieldCondition,MatchValue

def document_service_mapping()->dict[str,list[str]]:
    """
    Fetch document-service relationships from PostgreSQL.

    Returns:
        {
            "DOC-001": ["Payment Service"],
            "DOC-003": ["Inventory Service", "Payment Service"]
        }
    """
    query=text("""
    select drs.document_id,s.service_name
    from document_related_services drs
    join services s
    on drs.service_id=s.service_id
    order by drs.document_id, s.service_name
    """)

    mapping: defaultdict[str,list[str]]=defaultdict(list)

    with engine.connect() as connection:
        results = connection.execute(query).mappings().all()
    for records in results:
        mapping[records["document_id"]].append(records["service_name"])
    return dict(mapping)


def enrich_qdrant_payloads()->None:
    """
    Add related_services to every Qdrant point
    belonging to a mapped document.
    """
    document_mapping = document_service_mapping()
    print(f"Documents with service mappings: {len(document_mapping)}")
    for document_id, service_names in document_mapping.items():

        client.set_payload(
            collection_name=COLLECTION_NAME,
            payload={
                "related_services": service_names
            },
            points=Filter(
                must=[
                    FieldCondition(
                        key="document_id",
                        match=MatchValue(value=document_id)
                    )
                ]
            )
        )
        print(
            f"Updated {document_id}: {service_names}"
        )

    print("\nMetadata enrichment completed.")

if __name__ == "__main__":
    try:
        enrich_qdrant_payloads()
    finally:
        client.close()
        engine.dispose()
