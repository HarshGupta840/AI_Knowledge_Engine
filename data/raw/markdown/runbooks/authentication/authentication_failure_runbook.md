# Authentication Failure Runbook

## 1. Purpose and Scope
Guide the Platform Team through token-validation failures and Authentication Service unavailability.

Primary service: Authentication Service (`SVC-002`).

## 2. Initial Assessment
1. Identify affected callers and time window.
2. Check Authentication Service health.
3. Inspect application logs and validation error categories.
4. Determine whether failures affect all tokens or a subset.
5. Review recent deployments and configuration changes.

## 3. Token Validation Failures
1. Check token expiration and issuer/audience expectations.
2. Verify validation configuration and key/certificate availability through approved secure procedures.
3. Compare failures across affected callers.
4. Inspect recent changes to token issuance or validation.
5. Avoid copying raw tokens into tickets or logs.

## 4. Service Unavailability
1. Check process and health endpoint status.
2. Review infrastructure and application errors.
3. Verify network reachability from Payment Service.
4. Inspect resource saturation and recent changes.
5. Engage the relevant platform or infrastructure operator.

## 5. Downstream Impact
Payment Service (`SVC-001`) depends on Authentication Service for token validation. If payment requests are affected, coordinate with the Payments Team. Order Management (`SVC-004`) may be indirectly affected because it depends on Payment Service.

## 6. Recovery Verification
Validate service health and perform an approved token-validation test. Ask the Payments Team to confirm that payment requests can complete through the normal workflow.

## 7. Related Documents
- `service_docs/authentication_service.md`
- `service_docs/payment_service.md`
- `architecture/system_architecture.md`
- `runbooks/common/incident_response_runbook.md`
