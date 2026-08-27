# Privilege Escalation

## Trigger

Unexpected administrator grants, policy attachments, role-assignment creation, permission-boundary changes, custom-role edits, or abuse of role/service-account impersonation.

## Investigate

1. Capture the before/after policy and the event that changed it.
2. Identify the initiating principal, original permissions, source session, authentication method, and change channel (console, CLI, API, Terraform, pipeline).
3. Review the actor's actions before and after the grant for credential creation, defense evasion, data access, and lateral movement.
4. Determine whether the change matches an approved ticket, deployment, or privileged-access workflow.

| Provider | High-value events |
|---|---|
| AWS | AttachUserPolicy, PutUserPolicy, CreatePolicyVersion, UpdateAssumeRolePolicy, PassRole |
| Azure | roleAssignments/write, roleDefinitions/write, eligible/active PIM assignment changes |
| GCP | SetIamPolicy, CreateRole, UpdateRole, GenerateAccessToken, service-account impersonation |

## Contain safely

- Export effective permissions and audit events first.
- Remove only the unauthorized grant; avoid deleting the identity during initial containment.
- Revoke the actor's sessions and disable implicated credentials.
- Protect logging, key management, identity, and security tooling from further changes.
- If infrastructure as code owns the policy, correct the source and lock the pipeline to prevent automatic reintroduction.

## Recover and improve

Restore approved access, rotate reachable secrets, verify no secondary administrators or trust relationships remain, and add detections for both the privilege change and subsequent privileged actions.

