# Inventory Service

## 1. Service Overview
The Inventory Service maintains product stock information and provides availability data to the commerce platform.

- Service ID: `SVC-005`
- Owning team: Supply Chain Team (`TEAM-005`)
- Status: ACTIVE
- Criticality: HIGH

## 2. Responsibilities
- Maintain product inventory quantities.
- Provide stock availability information.
- Process stock updates.
- Synchronize inventory information.
- Detect and investigate inventory inconsistencies.
- Provide inventory status to dependent services.

## 3. Direct Dependencies
No direct internal service dependencies are recorded for Inventory Service in the initial service catalog.

## 4. Dependent Services
### Order Management Service (`SVC-004`)
The Order Management Service depends on Inventory Service availability information when validating product requests.

## 5. Typical Availability Flow
1. Order Management submits a product availability request.
2. Inventory Service validates the product reference.
3. It retrieves the current available quantity.
4. It returns an availability result.
5. Stock changes are processed and synchronized according to inventory rules.

## 6. Known Failure Scenarios
### Inventory synchronization failure
Stock updates may be delayed, rejected, or inconsistently propagated. This can lead to stale availability information.

### Slow inventory responses
Database latency, processing backlogs, or resource constraints may increase response times and delay order processing.

## 7. Troubleshooting Guidance
1. Check Inventory Service health and application logs.
2. Inspect synchronization job status and recent failures.
3. Compare relevant stock records and update timestamps.
4. Check database query latency and resource utilization.
5. Review API response times and timeouts.
6. Determine whether Order Management is receiving stale or slow responses.
7. Coordinate with the Commerce Team if order processing is affected.

## 8. Ownership and Escalation
The Supply Chain Team owns inventory data reliability, stock synchronization, and service performance. Coordinate with the Commerce Team when inventory issues affect orders.

## 9. Related Documents
- `service_docs/order_management_service.md`
- `architecture/system_architecture.md`
- `runbooks/inventory/inventory_sync_failure_runbook.md`
- `postmortems/INC-003_inventory_synchronization_failure.md`
