# Inventory Synchronization Failure Runbook

## 1. Purpose and Scope
Guide the Supply Chain Team through stale stock data, failed synchronization, and slow inventory responses.

Primary service: Inventory Service (`SVC-005`).

## 2. Initial Assessment
1. Identify affected products or inventory records.
2. Record the time of the last successful update.
3. Check Inventory Service health and synchronization-job status.
4. Inspect failed job records and application logs.
5. Determine whether the issue is isolated or widespread.

## 3. Synchronization Failure
1. Inspect the synchronization job's last run and error category.
2. Check source and destination record timestamps.
3. Identify rejected, delayed, or duplicated updates.
4. Verify database connectivity and storage capacity.
5. Follow the approved replay or reconciliation procedure.
6. Preserve evidence before manually correcting records.

## 4. Slow Inventory Responses
1. Review API latency and request volume.
2. Inspect database query performance.
3. Check resource utilization and connection saturation.
4. Identify whether latency is affecting Order Management (`SVC-004`).
5. Coordinate with the Commerce Team on customer and order impact.

## 5. Recovery Verification
Confirm synchronization has completed, representative stock records are consistent, and Order Management receives current availability responses.

## 6. Related Documents
- `service_docs/inventory_service.md`
- `service_docs/order_management_service.md`
- `runbooks/common/incident_response_runbook.md`
