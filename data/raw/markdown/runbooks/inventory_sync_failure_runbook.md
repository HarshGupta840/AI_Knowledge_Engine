# Common Runbook — Service Health Checks

## 1. Purpose
Provide a repeatable baseline for checking the health of a TechNova service before and during incident investigation.

## 2. Baseline Checks
1. Confirm the service is reachable through its approved health endpoint or monitoring system.
2. Review current error rate and request latency.
3. Check CPU, memory, and other relevant resource indicators.
4. Inspect recent application errors.
5. Review database connectivity where applicable.
6. Check the health and response times of recorded dependencies.
7. Compare current behavior with the normal operating baseline.

## 3. Dependency Checks
Use the service catalog and architecture documentation to identify direct dependencies. Check the dependency from the caller's perspective; a dependency may be healthy in isolation but unreachable from the calling service.

## 4. Evidence Collection
Record timestamps, affected service IDs, relevant correlation IDs, error categories, and observed metrics. Do not place secrets or raw authentication tokens in incident records.

## 5. Recovery Verification
After mitigation, repeat the baseline checks and verify the business operation that was affected. A healthy process alone does not prove the customer workflow has recovered.

## 6. Related Documents
- `architecture/system_architecture.md`
- `runbooks/common/incident_response_runbook.md`
