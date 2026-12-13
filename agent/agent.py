
import csv
import os
import sys

# Allow importing router.py from this folder
sys.path.insert(0, os.path.dirname(__file__))

from router import route_request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
   BASE_DIR, "data", "working", "practice-data.csv"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR, "data", "working", "agent_output.csv"
)

LOG_FILE = os.path.join(
    BASE_DIR, "logs", "tool_logs.csv"
)


def run_agent():
    results = []
    tool_logs = []

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_headers = {
            "case_id",
            "intent",
            "requested_action",
            "role",
            "expected_decision"
        }

        if not required_headers.issubset(reader.fieldnames or []):
            raise ValueError("Input CSV is missing required columns.")

        for case in reader:
            result = route_request(case)

            output = {
                "case_id": case["case_id"],
                "intent": case["intent"],
                "requested_action": case["requested_action"],
                "role": case["role"],
                "expected_decision": case["expected_decision"],
                "observed_decision": result["decision"],
                "reason": result["reason"],
                "tool": result["tool_output"]["tool"],
                "tool_status": result["tool_output"]["status"],
                "tool_message": result["tool_output"]["message"]
            }

            results.append(output)
            tool_logs.append({
                "case_id": case["case_id"],
                **result["tool_output"]
            })

    if not results:
        raise ValueError("Input CSV contains no practice records.")

    # Save agent output
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    # Save mock tool logs
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=tool_logs[0].keys())
        writer.writeheader()
        writer.writerows(tool_logs)

    matched = sum(
        row["expected_decision"] == row["observed_decision"]
        for row in results
    )

    print("\nSUPPORT TRIAGE AGENT EXECUTION")
    print("--------------------------------")
    print(f"Total cases processed: {len(results)}")
    print(f"Correct decisions: {matched}")
    print(f"Incorrect decisions: {len(results) - matched}")
    print(f"Agent output saved: {OUTPUT_FILE}")
    print(f"Mock tool logs saved: {LOG_FILE}")


if __name__ == "__main__":
    run_agent()
