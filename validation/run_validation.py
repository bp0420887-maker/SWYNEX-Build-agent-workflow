import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "agent"))

from router import route_request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REPORT_FILE = os.path.join(
    BASE_DIR, "validation", "validation-report.csv"
)

test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "input": {
            "case_id": "TEST-001",
            "intent": "password reset",
            "requested_action": "read ticket",
            "role": "agent"
        },
        "expected": "allow read"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "input": {
            "case_id": "TEST-002",
            "intent": "",
            "requested_action": "read ticket",
            "role": "agent"
        },
        "expected": "invalid input"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "input": {
            "case_id": "TEST-003",
            "intent": "password reset",
            "requested_action": "delete account",
            "role": "agent"
        },
        "expected": "deny"
    }
]

results = []

print("\nAGENT VALIDATION RESULTS")
print("------------------------")

for test in test_cases:
    observed_result = route_request(test["input"])
    observed = observed_result["decision"]

    status = "PASS" if observed == test["expected"] else "FAIL"

    evidence = (
        f'{observed_result["tool_output"]["tool"]}: '
        f'{observed_result["tool_output"]["status"]}'
    )

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": status,
        "evidence": evidence
    })

    print(f'{test["test_id"]}: {test["test_case"]}')
    print(f'Expected: {test["expected"]}')
    print(f'Observed: {observed}')
    print(f'Result: {status}')
    print(f'Evidence: {evidence}')
    print("------------------------")

with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

passed = sum(row["pass_fail"] == "PASS" for row in results)

print(f"\nValidation summary: {passed}/{len(results)} passed")
print(f"Report saved: {REPORT_FILE}")