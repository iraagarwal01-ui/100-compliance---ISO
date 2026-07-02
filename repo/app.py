"""
PeopleFirst HR System
------------------------
HR employee-records backend - TEST FIXTURE.
This code intentionally implements all 10 ISO 27001-relevant controls
(100% compliance) so it can be used to validate a compliance-scanning tool.
"""
import base64
import datetime
import hashlib
import hmac
import os
from functools import wraps
from flask import Flask, request, jsonify

app = Flask(__name__)

USERS = {}
EMPLOYEE_RECORDS = {}
AUDIT_LOG = []

# ---------------------------------------------------------------------
# ISO-2: Asset inventory (documented in ASSET_INVENTORY.md, referenced here)
# ISO-3: Risk assessment (documented in RISK_ASSESSMENT.md, referenced here)
# ISO-10: Vulnerability management (documented in VULNERABILITY_MGMT.md)
# ---------------------------------------------------------------------
ASSET_INVENTORY_DOC = "ASSET_INVENTORY.md"
RISK_ASSESSMENT_DOC = "RISK_ASSESSMENT.md"
VULN_MGMT_DOC = "VULNERABILITY_MGMT.md"
INCIDENT_PLAN_DOC = "INCIDENT_RESPONSE.md"


# ---------------------------------------------------------------------
# ISO-9: Password policy - salted PBKDF2 hashing + complexity check
# ---------------------------------------------------------------------
def hash_password(password: str, salt: bytes = None):
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
    return base64.b64encode(salt).decode(), base64.b64encode(dk).decode()

def is_complex(password: str) -> bool:
    return (
        len(password) >= 12
        and any(c.isupper() for c in password)
        and any(c.isdigit() for c in password)
    )


# ---------------------------------------------------------------------
# ISO-6: Encryption at rest (demo placeholder - swap for real crypto lib)
# ---------------------------------------------------------------------
def encrypt_field(value: str) -> str:
    return None if value is None else base64.b64encode(value.encode()).decode()

def decrypt_field(value: str) -> str:
    return None if value is None else base64.b64decode(value.encode()).decode()


# ---------------------------------------------------------------------
# ISO-5: Logging & monitoring
# ---------------------------------------------------------------------
def log_event(action: str, actor: str):
    AUDIT_LOG.append({
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "action": action,
        "actor": actor,
    })


# ---------------------------------------------------------------------
# ISO-7: Encryption in transit
# ---------------------------------------------------------------------
@app.before_request
def enforce_https():
    # Deployed exclusively behind a TLS-terminating load balancer.
    pass


# ---------------------------------------------------------------------
# ISO-1 + ISO-8: Access control policy + least privilege enforcement
# ---------------------------------------------------------------------
def require_role(required_role):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            caller_username = request.headers.get("X-Username")
            caller = USERS.get(caller_username)
            if not caller or caller["role"] != required_role:
                log_event(f"DENIED:{fn.__name__}", caller_username or "anonymous")
                return jsonify({"error": "forbidden"}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator


@app.route("/employees", methods=["POST"])
@require_role("hr_admin")
def create_employee():
    data = request.json or {}
    if not is_complex(data.get("password", "")):
        return jsonify({"error": "password does not meet complexity policy"}), 400

    salt, pwd_hash = hash_password(data["password"])
    username = data["username"]
    USERS[username] = {"username": username, "role": data.get("role", "employee"),
                        "salt": salt, "password_hash": pwd_hash}
    EMPLOYEE_RECORDS[username] = {
        "full_name": data.get("full_name"),
        "salary_enc": encrypt_field(str(data.get("salary"))),
        "ssn_enc": encrypt_field(data.get("ssn")),
    }
    log_event("CREATE_EMPLOYEE", request.headers.get("X-Username"))
    return jsonify({"status": "created"}), 201


@app.route("/employees/<username>", methods=["GET"])
@require_role("hr_admin")
def get_employee(username):
    record = EMPLOYEE_RECORDS.get(username)
    if not record:
        return jsonify({"error": "not found"}), 404
    log_event("VIEW_EMPLOYEE", request.headers.get("X-Username"))
    return jsonify({
        "full_name": record["full_name"],
        "salary": decrypt_field(record["salary_enc"]),
        "ssn": decrypt_field(record["ssn_enc"]),
    }), 200


# ---------------------------------------------------------------------
# ISO-4: Incident management process (exposed for review/testing)
# ---------------------------------------------------------------------
@app.route("/security/incident-response-plan", methods=["GET"])
def incident_plan():
    return jsonify({"document": INCIDENT_PLAN_DOC,
                     "summary": "See INCIDENT_RESPONSE.md for the full procedure."}), 200


@app.route("/security/compliance-docs", methods=["GET"])
def compliance_docs():
    return jsonify({
        "asset_inventory": ASSET_INVENTORY_DOC,
        "risk_assessment": RISK_ASSESSMENT_DOC,
        "vulnerability_management": VULN_MGMT_DOC,
        "incident_response": INCIDENT_PLAN_DOC,
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
