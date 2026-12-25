# Order Processing Runbook

## 1. Purpose and Scope
Guide the Commerce Team through order-processing failures, latency, and dependency-related problems.

Primary service: Order Management Service (`SVC-004`).

## 2. Initial Assessment
1. Identify affected order references and time window.
2. Determine the order state and customer-visible impact.
3. Check Order Management Service health and logs.
4. Inspect dependency calls to Payment Service and Inventory Service.
5. Avoid replaying state-changing requests until the original outcome is known.

## 3. Payment Dependency Problems
1. Inspect the payment response associated with the order.
2. Check Payment Service (`SVC-001`) health.
3. Verify transaction state before retrying.
4. If authentication validation is implicated, engage Platform Team because Payment Service depends on Authentication Service (`SVC-002`).
5. Coordinate with Payments Team on transaction recovery.

## 4. Inventory Dependency Problems
1. Inspect the inventory request and response.
2. Check Inventory Service (`SVC-005`) health and response latency.
3. Verify stock data freshness.
4. Engage the Supply Chain Team for synchronization problems.
5. Confirm that order state is consistent after recovery.

## 5. Order Processing Latency
Review request latency, dependency response times, database performance, resource utilization, and timeout/retry patterns. Identify the slowest operation before changing timeout settings.

## 6. Recovery Verification
Verify representative orders through the normal workflow. Confirm inventory and payment outcomes and check that order state is consistent.

## 7. Related Documents
- `service_docs/order_management_service.md`
- `service_docs/payment_service.md`
- `service_docs/inventory_service.md`
- `runbooks/common/incident_response_runbook.md`
