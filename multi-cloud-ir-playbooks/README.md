# Multi-Cloud Incident Response Playbooks

Provider-aware playbooks for investigating and containing common attacks across AWS, Azure, and Google Cloud. They follow a consistent lifecycle: validate, scope, preserve evidence, contain, eradicate, recover, and improve.

## Playbook index

| Scenario | Primary evidence | Initial containment |
|---|---|---|
| Credential compromise | CloudTrail, Entra sign-ins, GCP Audit Logs | Revoke sessions and disable exposed credentials |
| Privilege escalation | IAM/RBAC audit events and policy history | Remove unauthorized grants and isolate actor |
| Public cloud resource | Config/activity/audit logs and access logs | Restrict public access without destroying evidence |
| Suspicious data access | Object/data audit logs and network telemetry | Block actor/path and preserve affected data |

## Operating principles

- Confirm business ownership and preserve evidence before changing resources.
- Prefer reversible containment. Do not delete identities, logs, keys, or resources during initial response.
- Record every query, timestamp, decision, approver, and action in the incident timeline.
- Use a second reviewer for high-impact actions and validate access after containment.
- Adapt commands to the organization; examples intentionally use placeholders.

Use [`templates/incident-record.md`](templates/incident-record.md) to document execution.

