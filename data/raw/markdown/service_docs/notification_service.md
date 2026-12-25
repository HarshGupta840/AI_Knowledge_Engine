# Notification Service

## 1. Service Overview
The Notification Service delivers transactional and operational messages to TechNova customers, initially through email.

- Service ID: `SVC-003`
- Owning team: Communications Team (`TEAM-003`)
- Status: ACTIVE
- Criticality: MEDIUM

## 2. Responsibilities
- Accept notification events from internal services.
- Validate notification requests and recipient details.
- Prepare messages for configured delivery channels.
- Submit messages to the delivery provider.
- Track delivery outcomes.
- Handle failed delivery attempts according to retry policy.

## 3. Direct Dependencies
No direct service dependencies are recorded for the Notification Service in the initial service catalog. External delivery-provider integrations are operational dependencies but are not represented in the initial internal service-dependency table.

## 4. Event Sources
### Payment Service (`SVC-001`)
The Payment Service sends payment-related notification events. A notification failure may delay customer communication even when the payment itself succeeded.

## 5. Typical Delivery Flow
1. An internal service emits a notification event.
2. The Notification Service validates the event and recipient.
3. It prepares the message.
4. It submits the message to the configured delivery provider.
5. It records the provider response and delivery status.
6. Eligible failures may be retried according to policy.

## 6. Known Failure Scenarios
### Notification delivery delay
Provider degradation, processing backlogs, or retry queues can delay messages.

### Notification delivery failure
Invalid recipient details, provider rejection, configuration problems, or message-processing errors can prevent delivery.

## 7. Troubleshooting Guidance
1. Confirm whether the underlying business event occurred.
2. Inspect the notification request and processing status.
3. Check queue depth and age of the oldest pending message.
4. Review provider response codes and connectivity.
5. Validate recipient details without exposing unnecessary personal data.
6. Inspect retry and dead-letter records.
7. Coordinate with the source service team if events are not being produced.

## 8. Ownership and Escalation
The Communications Team owns notification delivery reliability and provider integration. Coordinate with the Payments Team when payment events are missing or malformed.

## 9. Related Documents
- `service_docs/payment_service.md`
- `architecture/system_architecture.md`
- `runbooks/notification/notification_delivery_runbook.md`
- `postmortems/INC-002_notification_delivery_delay.md`
