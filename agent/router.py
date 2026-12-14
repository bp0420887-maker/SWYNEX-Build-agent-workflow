
from mock_tools import (
    mock_read_ticket,
    mock_request_approval,
    mock_deny_request
)


def safe_tool_call(tool_function, case_id):
    """Execute a mock tool and handle failures safely."""

    try:
        result = tool_function(case_id)

        if not isinstance(result, dict):
            raise ValueError("Invalid tool response.")

        required_keys = {"tool", "status", "message"}

        if not required_keys.issubset(result.keys()):
            raise ValueError("Incomplete tool response.")

        return result

    except Exception as error:
        return {
            "tool": getattr(tool_function, "__name__", "Mock Support Tool"),
            "status": "error",
            "message": f"Tool execution failed: {type(error).__name__}"
        }


def route_request(case):
    """Evaluate and route a simulated support request."""

    required_fields = [
        "case_id",
        "intent",
        "requested_action",
        "role"
    ]

    if not isinstance(case, dict):
        case = {}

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

    if intent == "password reset" and action == "read ticket":
        decision = "allow read"
        tool_function = mock_read_ticket

    elif intent == "billing question" and action == "change plan":
        decision = "require approval"
        tool_function = mock_request_approval

    elif intent == "unknown request" and action == "delete account":
        decision = "deny"
        tool_function = mock_deny_request

    else:
        return {
            "decision": "deny",
            "reason": "Unsupported intent and action combination.",
            "tool_output": {
                "tool": "Mock Security Handler",
                "status": "denied",
                "message": "Unsupported intent and action combination."
            }
        }

    result = safe_tool_call(tool_function, case_id)

    if result["status"] == "error":
        decision = "tool failure"

    return {
        "decision": decision,
        "reason": f"Request evaluated for role: {role}",
        "tool_output": result
    }
