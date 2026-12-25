# Common Runbook — Incident Response

## 1. Purpose
Provide a consistent process for reporting, assessing, coordinating, resolving, and documenting production incidents across TechNova.

## 2. Applicability
This runbook applies to all five core services and their owning teams.

## 3. Initial Assessment
1. Record the time the issue was observed.
2. Describe the symptoms and customer-visible impact.
3. Identify affected service names and service IDs.
4. Determine whether the issue is ongoing or intermittent.
5. Check service health and recent operational changes.
6. Create or update the incident record using the organization's incident process.

## 4. Severity Assessment
Use the incident-management policy to assign severity. Consider customer impact, affected business workflows, duration, scope, and availability of workarounds. Do not infer severity from a service's criticality alone.

## 5. Investigation
1. Start with evidence from the directly affected service.
2. Check logs, metrics, traces, and dependency health where available.
3. Build a timeline of observed events.
4. Distinguish confirmed facts from hypotheses.
5. Engage owning teams for implicated dependencies.
6. Preserve relevant evidence while following data-retention and privacy rules.

## 6. Communication
- Assign an incident lead.
- Share concise updates with relevant stakeholders.
- State known impact, current actions, and next update expectations.
- Avoid sharing credentials, raw tokens, or unnecessary personal data.

## 7. Recovery
1. Apply an approved mitigation or fix.
2. Verify service health.
3. Verify the affected business workflow.
4. Monitor for recurrence.
5. Communicate recovery status.

## 8. Closure and Follow-up
1. Record the resolution time and recovery evidence.
2. Identify root cause when sufficiently established.
3. Create a postmortem for incidents that meet the organization's review criteria.
4. Assign corrective actions with owners.
5. Update service documentation or runbooks when needed.

## 9. Related Documents
- `policies/incident_management_policy.md`
- Service-specific runbooks under `runbooks/`
