#!/usr/bin/env python3
"""
validate_compliance.py
-----------------------
Scores a repo's COMPLIANCE.md checklist and confirms it matches the
TARGET_PERCENT this repo was built to demonstrate.

Checklist format expected in COMPLIANCE.md:
  - [x] Item that IS implemented
  - [ ] Item that is NOT implemented

Usage:
  python3 validate_compliance.py
"""
import re
import sys
import os

TARGET_PERCENT = int(os.environ.get("TARGET_PERCENT", "-1"))
COMPLIANCE_FILE = "COMPLIANCE.md"

def main():
    if not os.path.exists(COMPLIANCE_FILE):
        print(f"ERROR: {COMPLIANCE_FILE} not found in current directory.")
        sys.exit(1)

    with open(COMPLIANCE_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    checked = re.findall(r"^- \[[xX]\]", text, re.MULTILINE)
    unchecked = re.findall(r"^- \[ \]", text, re.MULTILINE)
    total = len(checked) + len(unchecked)

    if total == 0:
        print("ERROR: No checklist items found (expected lines like '- [x] ...').")
        sys.exit(1)

    pct = round((len(checked) / total) * 100)

    print(f"Checklist items found : {total}")
    print(f"Implemented (checked) : {len(checked)}")
    print(f"Missing (unchecked)   : {len(unchecked)}")
    print(f"Computed compliance % : {pct}%")

    if TARGET_PERCENT >= 0:
        print(f"Target compliance %   : {TARGET_PERCENT}%")
        if pct == TARGET_PERCENT:
            print("RESULT: PASS - computed percentage matches target.")
        else:
            print("RESULT: FAIL - computed percentage does NOT match target.")
            sys.exit(2)
    else:
        print("(No TARGET_PERCENT env var set - skipping pass/fail check.)")

if __name__ == "__main__":
    main()
