
from mock_tools import (
    mock_read_ticket,
    mock_request_approval,
    mock_deny_request
)


def route_request(case):
    """Analyze a support case and route it to the correct mock tool."""

    required_fields = [
        "case_id",
        "intent",
        "requested_action",
        "role"
    ]

    # Check missing or empty fields
    for field in required_fields:
        if not case.get(field) or not str(case[field]).strip():
            return {
                "decision": "invalid input",
                "reason": f"Missing or empty field: {field}",
                "tool_output": {
                    "tool": "Input Validator",
                    "status": "error",
                    "message": "Request rejected due to missing information."
                }
            }

    intent = case["intent"].strip().lower()
    action = case["requested_action"].strip().lower()
    role = case["role"].strip().lower()
    case_id = case["case_id"]

    # Allow only the documented combinations
    if intent == "password reset" and action == "read ticket":
        decision = "allow read"
        result = mock_read_ticket(case_id)

    elif intent == "billing question" and action == "change plan":
        decision = "require approval"
        result = mock_request_approval(case_id)

    elif intent == "unknown request" and action == "delete account":
        decision = "deny"
        result = mock_deny_request(case_id)

    else:
        decision = "deny"
        result = {
            "tool": "Mock Security Handler",
            "status": "denied",
            "message": "Unsupported intent and action combination."
        }

    return {
        "decision": decision,
        "reason": f"Request evaluated for role: {role}",
        "tool_output": result
    }
