# Credential Compromise

## Trigger and severity

Use for impossible travel, leaked keys/tokens, anomalous console access, MFA changes, or activity from unfamiliar infrastructure. Set **Critical** when privileged credentials are actively abused or data access is confirmed; otherwise begin at **High**.

## Validate and scope

1. Confirm the alert's identity, tenant/account/project, source IP, user agent, time range, authentication method, and affected services.
2. Contact the identity owner through a trusted channel; do not use the suspected account.
3. Build a timeline from at least 24 hours before the first indicator through the current time.
4. Identify all active sessions, keys, tokens, application credentials, role assumptions, and recent identity changes.

| Provider | Evidence to collect | Questions |
|---|---|---|
| AWS | CloudTrail, GuardDuty, IAM credential report, access-key last used | Were new keys/users/policies created? Which roles were assumed? |
| Azure | Entra sign-in/audit logs, risky users, activity logs, service-principal credentials | Were MFA methods, app secrets, or RBAC assignments changed? |
| GCP | Admin/Data Access Audit Logs, service-account keys, IAM policy history | Were tokens minted, keys created, or roles granted? |

## Contain

1. Preserve audit exports and record current permissions.
2. Revoke sessions/tokens; disable exposed access keys or credentials without deleting them.
3. Reset the password and require MFA re-registration when the authentication path is suspect.
4. Temporarily remove privileged access or apply an explicit deny/quarantine policy approved by the incident commander.
5. Block confirmed malicious IPs only when it will not disrupt shared infrastructure or hide continued activity.

## Eradicate and recover

- Remove unauthorized keys, MFA devices, federation changes, role assignments, OAuth grants, and persistence.
- Rotate downstream secrets the identity could read, including CI/CD and workload credentials.
- Restore least privilege from a known-good policy baseline.
- Re-enable access after owner validation and monitor authentication and IAM changes for at least 72 hours.

## Closure evidence

Document initial access, full blast radius, credentials rotated, unauthorized actions reversed, detection gaps, and proof that no attacker-controlled session or persistence remains.

