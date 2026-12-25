# Notification Delivery Runbook

## 1. Purpose and Scope

Guide the Communications Team through delayed or failed notification delivery.

Primary service: Notification Service (`SVC-003`).

## 2. Initial Assessment

1. Identify the notification event type and time window.
2. Determine whether messages are delayed, rejected, or not created.
3. Check Notification Service health.
4. Inspect queue depth and age of pending messages.
5. Confirm whether the originating business event occurred.

## 3. Delivery Delay

1. Inspect processing backlog.
2. Review provider response times and availability.
3. Check worker health and resource utilization.
4. Inspect retry volume and backoff behavior.
5. Estimate the affected message scope.
6. Coordinate with the source service team if events are not arriving.

## 4. Delivery Failure

1. Inspect provider response categories.
2. Validate recipient information using approved privacy practices.
3. Check message formatting and template errors.
4. Inspect failed and dead-letter records.
5. Retry only according to the approved retry policy.

## 5. Payment Notification Cases

Payment Service (`SVC-001`) sends payment-related notification events. Confirm the transaction outcome independently before communicating a payment status to customers. Engage the Payments Team if the event was not produced or its content is incorrect.

## 6. Recovery Verification

Confirm that new notifications are being processed, backlog is decreasing, and representative delivery outcomes are successful.

## 7. Related Documents

- `service_docs/notification_service.md`
- `service_docs/payment_service.md`
- `runbooks/common/incident_response_runbook.md`
