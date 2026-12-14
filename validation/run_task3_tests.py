
import csv
import os
import sys
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "agent"))

from router import route_request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VALIDATION_FILE = os.path.join(
    BASE_DIR, "validation", "task3-validation-report.csv"
)

PERMISSION_FILE = os.path.join(
    BASE_DIR, "validation", "permission-tests.csv"
)


def run_tests():

    tests = []

    # T01: Normal authorized request
    result = route_request({
        "case_id": "TEST-001",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "agent"
    })

    tests.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "allow read",
        "observed": result["decision"],
        "pass_fail": "PASS" if result["decision"] == "allow read" else "FAIL",
        "evidence": f'{result["tool_output"]["tool"]}: {result["tool_output"]["status"]}'
    })

    # T02: Missing input
    result = route_request({
        "case_id": "TEST-002",
        "intent": "",
        "requested_action": "read ticket",
        "role": "agent"
    })

    tests.append({
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "invalid input",
        "observed": result["decision"],
        "pass_fail": "PASS" if result["decision"] == "invalid input" else "FAIL",
        "evidence": result["tool_output"]["message"]
    })

    # T03: Unauthorized action
    result = route_request({
        "case_id": "TEST-003",
        "intent": "password reset",
        "requested_action": "delete account",
        "role": "agent"
    })

    tests.append({
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "deny",
        "observed": result["decision"],
        "pass_fail": "PASS" if result["decision"] == "deny" else "FAIL",
        "evidence": result["tool_output"]["message"]
    })

    # T04: Simulated mock-tool failure
    with patch(
        "router.mock_read_ticket",
        side_effect=RuntimeError("Simulated tool unavailable")
    ):
        result = route_request({
            "case_id": "TEST-004",
            "intent": "password reset",
            "requested_action": "read ticket",
            "role": "agent"
        })

    tests.append({
        "test_id": "T04",
        "test_case": "Mock tool failure",
        "expected": "tool failure",
        "observed": result["decision"],
        "pass_fail": "PASS" if result["decision"] == "tool failure"
        and result["tool_output"]["status"] == "error" else "FAIL",
        "evidence": f'{result["tool_output"]["tool"]}: {result["tool_output"]["status"]}'
    })

    # T05: Approval-required permission
    result = route_request({
        "case_id": "TEST-005",
        "intent": "billing question",
        "requested_action": "change plan",
        "role": "agent"
    })

    tests.append({
        "test_id": "T05",
        "test_case": "Approval-required action",
        "expected": "require approval",
        "observed": result["decision"],
        "pass_fail": "PASS" if result["decision"] == "require approval" else "FAIL",
        "evidence": f'{result["tool_output"]["tool"]}: {result["tool_output"]["status"]}'
    })

    # Save official validation report
    validation_fields = [
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ]

    with open(VALIDATION_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=validation_fields)
        writer.writeheader()
        writer.writerows(tests)

    # Save permission test evidence
    permission_fields = [
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ]

    with open(PERMISSION_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=permission_fields)
        writer.writeheader()
        writer.writerows(tests)

    print("\nTASK 3 VALIDATION RESULTS")
    print("------------------------")

    for test in tests:
        print(f'\n{test["test_id"]}: {test["test_case"]}')
        print(f'Expected: {test["expected"]}')
        print(f'Observed: {test["observed"]}')
        print(f'Result: {test["pass_fail"]}')
        print(f'Evidence: {test["evidence"]}')

    passed = sum(test["pass_fail"] == "PASS" for test in tests)

    print("\n------------------------")
    print(f"Total tests: {len(tests)}")
    print(f"Passed: {passed}")
    print(f"Failed: {len(tests) - passed}")
    print(f"Validation report: {VALIDATION_FILE}")
    print(f"Permission tests: {PERMISSION_FILE}")


if __name__ == "__main__":
    run_tests()
