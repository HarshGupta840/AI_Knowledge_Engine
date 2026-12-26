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
