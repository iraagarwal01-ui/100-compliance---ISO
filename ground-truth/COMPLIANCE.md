# ISO 27001 Compliance Checklist — PeopleFirst HR System

Target compliance level: **100% (10 of 10 controls)**

- [x] 1. Access control policy (RBAC via `require_role`)
- [x] 2. Asset inventory documented (`ASSET_INVENTORY.md`)
- [x] 3. Risk assessment documented (`RISK_ASSESSMENT.md`)
- [x] 4. Incident management process implemented (`INCIDENT_RESPONSE.md`)
- [x] 5. Logging & monitoring implemented (`log_event`, full audit trail)
- [x] 6. Encryption at rest for sensitive data (salary/SSN fields)
- [x] 7. Encryption in transit (TLS enforced)
- [x] 8. Least privilege enforced in code (`require_role` decorator on all sensitive routes)
- [x] 9. Password/credential policy enforced (PBKDF2 + salt + complexity check)
- [x] 10. Vulnerability / patch management process documented (`VULNERABILITY_MGMT.md`)

**Score: 10/10 = 100%**
