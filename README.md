# Cloud Security Detection & Response Portfolio

Hands-on portfolio demonstrating two practical security engineering projects:

1. **Cloud Detection-as-Code Pipeline** — Sigma rules are version controlled, validated, tested, converted to Splunk SPL, and packaged through GitHub Actions.
2. **Multi-Cloud Incident Response Playbooks** — repeatable AWS, Azure, and GCP investigation and containment procedures for common cloud attacks.

## Repository structure

```text
.
├── .github/workflows/detection-ci.yml
├── detection-as-code/
│   ├── rules/cloud/
│   ├── tests/
│   ├── tools/validate_rules.py
│   ├── pyproject.toml
│   └── README.md
└── multi-cloud-ir-playbooks/
    ├── playbooks/
    ├── templates/
    └── README.md
```

## Portfolio highlights

- Pull-request quality gates for syntax, metadata, field consistency, unit tests, and Splunk conversion
- Cloud-focused Sigma detections mapped to MITRE ATT&CK
- Provider-specific evidence sources, triage queries, containment steps, and recovery criteria
- Decision points and validation checks designed to prevent destructive containment actions

> This repository uses representative, sanitized examples. Queries and response actions must be tested against an organization's schemas, retention, and change-control requirements before production use.

## Author

Kushwanth Avutapalli

