# Public Cloud Resource Exposure

## Trigger

Public object storage, open management ports, anonymous database access, public snapshots/images, permissive firewall rules, or unintended internet-facing services.

## Triage

1. Identify the resource owner, data classification, exposure start time, configuration path, and whether access occurred.
2. Preserve the current configuration, policy history, access logs, flow logs, object logs, and relevant deployment commits.
3. Determine whether exposure was direct, inherited, policy-based, ACL-based, or caused by a public endpoint/network rule.

| Provider | Examples |
|---|---|
| AWS | S3 Block Public Access/ACL/policy, security groups, public RDS snapshots |
| Azure | Storage anonymous access/SAS, NSGs, public endpoints, shared image versions |
| GCP | `allUsers` IAM grants, Cloud Storage ACLs, VPC firewall rules, public SQL IPs |

## Contain

- Apply the narrowest reversible restriction that stops public access.
- Preserve existing data and logs; do not delete the resource as the first response.
- Rotate exposed SAS URLs, signed URLs, credentials, connection strings, and embedded secrets.
- If a production service requires public access, place it behind approved edge controls and restrict management paths.

## Determine impact

Review access logs for downloads, listings, scans, unusual volume, unfamiliar autonomous systems, and access to sensitive paths. Treat absence of logs as an evidence gap, not proof that access did not occur.

## Recovery

Validate from an external network that access is blocked, run configuration scans, correct the IaC source, add preventive policy/guardrails, and obtain data-owner and privacy/legal review when regulated data may have been exposed.

