# PeopleFirst HR System (Test Fixture)

Industry: HR
Compliance framework under test: **ISO 27001**
Intended score: **100% compliant**

Synthetic test fixture for validating a compliance-scanning tool. Not production code.

## Run locally
```bash
pip install -r requirements.txt
python3 app.py
```

## Validate the compliance score
```bash
TARGET_PERCENT=100 python3 validate_compliance.py
```

See `COMPLIANCE.md`, plus the supporting `ASSET_INVENTORY.md`, `RISK_ASSESSMENT.md`,
`VULNERABILITY_MGMT.md`, and `INCIDENT_RESPONSE.md` documents.
