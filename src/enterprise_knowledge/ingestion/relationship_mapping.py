#defines document-service relationships.
DOCUMENT_SERVICE_MAPPING = {

    # Service documentation
    "service_docs/payment_service.md": ["SVC-001"],
    "service_docs/authentication_service.md": ["SVC-002"],
    "service_docs/notification_service.md": ["SVC-003"],
    "service_docs/order_management_service.md": ["SVC-004"],
    "service_docs/inventory_service.md": ["SVC-005"],

    # Architecture documentation
    "architecture/system_architecture.md": [
        "SVC-001",
        "SVC-002",
        "SVC-003",
        "SVC-004",
        "SVC-005"
    ],

    # Service runbooks
    "runbooks/payment/payment_failure_runbook.md": ["SVC-001"],

"runbooks/authentication/authentication_failure_runbook.md": [
    "SVC-002"
],

"runbooks/notification/notification_delivery_runbook.md": [
    "SVC-003"
],

"runbooks/order_management/order_processing_runbook.md": [
    "SVC-004"
],

"runbooks/inventory/inventory_sync_failure_runbook.md": [
    "SVC-005"
],

    # Incident postmortems
    "postmortems/INC-001_payment_processing_failure.md": [
        "SVC-001",
        "SVC-002"
    ],

    "postmortems/INC-002_notification_delivery_delay.md": [
        "SVC-003"
    ],

    "postmortems/INC-003_inventory_synchronization_failure.md": [
        "SVC-004",
        "SVC-005"
    ],

    "postmortems/INC-004_authentication_service_outage.md": [
        "SVC-001",
        "SVC-002"
    ],

    "postmortems/INC-005_order_processing_latency.md": [
        "SVC-001",
        "SVC-004",
        "SVC-005"
    ]
}



from collections import defaultdict

from sqlalchemy import text

from enterprise_knowledge.database.connection import engine


def get_document_service_mapping() -> dict[str, list[str]]:
    """
    Fetch document-service relationships from PostgreSQL.

    Returns:
        Dictionary mapping each document ID to its related services.
    """

    query = text("""
        SELECT
            drs.document_id,
            s.service_name
        FROM document_related_services AS drs
        JOIN services AS s
            ON drs.service_id = s.service_id
        ORDER BY drs.document_id, s.service_name
    """)

    mapping = defaultdict(list)

    with engine.connect() as connection:
        results = connection.execute(query).mappings().all()

    for record in results:
        mapping[record["document_id"]].append(
            record["service_name"]
        )

    return dict(mapping)


if __name__ == "__main__":
    document_services = get_document_service_mapping()

    for document_id, services in document_services.items():
        print(f"{document_id}: {services}")
