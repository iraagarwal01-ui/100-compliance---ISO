# Risk Assessment — PeopleFirst HR System

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Unauthorized access to salary/SSN data | Medium | High | RBAC + encryption at rest, audit logging |
| Credential brute-forcing | Medium | Medium | Salted PBKDF2 hashing, password complexity policy |
| Data exfiltration in transit | Low | High | TLS enforced at load balancer |
| Insider misuse of HR admin role | Low | High | Access-controlled endpoints, full audit trail |

Reviewed annually and after any material system change.
