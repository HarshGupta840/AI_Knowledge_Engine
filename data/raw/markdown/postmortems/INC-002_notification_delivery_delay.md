# Incident Postmortem — INC-002 Notification Delivery Delay

## 1. Incident Metadata
- Incident ID: INC-002
- Title: Notification Delivery Delay
- Severity: MEDIUM
- Status: RESOLVED
- Started: 2026-12-03 14:00 (UTC+05:30)
- Resolved: 2026-12-03 15:45 (UTC+05:30)
- Primary service: Notification Service (`SVC-003`)
- Primary team: Communications Team

## 2. Summary
Customer email notifications were delayed during the incident window.

## 3. Customer and Business Impact
Customers may have received transactional email notifications later than expected. A notification delay should not be interpreted as proof that the underlying payment or order operation failed.

## 4. Detection
The incident was recorded as a notification delivery delay affecting Notification Service.

## 5. Investigation
The Communications Team should review message-processing backlog, delivery-provider responses, worker health, and retry behavior. Detailed provider logs are not part of this synthetic dataset.

## 6. Root Cause
The initial incident record describes a notification delivery delay but does not specify a confirmed technical root cause. Provider degradation or processing backlog are investigation hypotheses, not established facts.

## 7. Resolution
The incident record indicates that the issue was resolved at the recorded resolution time. Specific remediation details are not available in the seed data.

## 8. Lessons Learned
- Track business-event status separately from notification-delivery status.
- Monitor queue depth and message age.
- Make delivery retries observable.

## 9. Follow-up Actions
- Add or review backlog and provider-latency alerts.
- Document notification retry and dead-letter procedures.
- Ensure support teams can verify the underlying transaction independently.

## 10. Related Documents
- `service_docs/notification_service.md`
- `runbooks/notification/notification_delivery_runbook.md`
