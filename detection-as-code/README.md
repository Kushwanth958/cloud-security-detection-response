# Cloud Detection-as-Code Pipeline

This project models an engineering workflow for safely promoting Sigma detections into Splunk. Analysts submit rules through pull requests; CI rejects malformed or incomplete content, runs unit tests, and converts accepted rules to SPL as a deployable artifact.

## Workflow

1. Create a feature branch and add or modify a Sigma rule.
2. Validate required metadata, UUID uniqueness, log source, ATT&CK tags, and detection structure.
3. Run tests that exercise valid and intentionally invalid rules.
4. Convert Sigma YAML to Splunk SPL with the official Sigma CLI backend.
5. Require peer review before merging and consuming the build artifact.

## Included detections

| Rule | Provider | ATT&CK | Purpose |
|---|---|---|---|
| AWS root console login without MFA | AWS | T1078.004 | Detect high-risk root sessions |
| AWS IAM policy attached to a user | AWS | T1098 | Detect persistence/privilege changes |
| Azure role assignment created | Azure | T1098.003 | Detect new privileged cloud access |
| GCP service-account key created | GCP | T1098.001 | Detect long-lived credential creation |

## Local use

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python tools/validate_rules.py rules
pytest -q
sigma convert -t splunk -p splunk_windows rules/cloud/*.yml
```

## Production considerations

- Replace generic source names and fields with normalized Splunk data models or organization-specific indexes.
- Add allowlists only after confirming ownership, expiry, and review requirements.
- Validate rules against representative positive and negative events before deployment.
- Track rule owner, review date, alert routing, runbook URL, and tuning history in the detection platform.

