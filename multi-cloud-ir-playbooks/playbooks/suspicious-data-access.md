# Suspicious Data Access

## Trigger

Unusual object reads, bulk downloads, sensitive database queries, cross-region access, abnormal snapshot/export creation, or access inconsistent with the identity's role.

## Scope and preserve

1. Record the identity, data resource, objects/tables, query or API, volume, time range, region, source IP, and user agent.
2. Export control-plane and data-plane logs; preserve affected object versions, database audit records, and network telemetry.
3. Compare activity with the user's baseline, job duties, approved tickets, and known applications.
4. Search for preceding credential, IAM, firewall, logging, encryption, and export changes.

| Provider | Evidence |
|---|---|
| AWS | CloudTrail data events, S3 access logs, GuardDuty, VPC Flow Logs, RDS audit logs |
| Azure | Storage/Key Vault diagnostics, SQL auditing, Entra sign-ins, Defender alerts |
| GCP | Data Access Audit Logs, Cloud Storage logs, BigQuery audit metadata, VPC Flow Logs |

## Contain

- Revoke the actor's sessions and disable implicated credentials.
- Deny access to the specific dataset or exfiltration path while preserving legitimate service availability.
- Suspend exports, replication, sharing links, and newly created snapshots after evidence capture.
- Escalate to privacy/legal and data owners based on classification and confirmed access, following the organization's notification process.

## Analyze and recover

Quantify records/objects accessed and determine whether data left the trusted boundary. Rotate reachable keys and secrets, restore least-privilege access, confirm logging coverage, and monitor the identity, resource, destination, and indicators for at least 72 hours.

