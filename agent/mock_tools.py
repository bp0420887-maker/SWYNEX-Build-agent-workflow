
def mock_read_ticket(case_id):
    """Simulate reading a support ticket."""
    return {
        "tool": "Mock Ticket Reader",
        "status": "success",
        "message": f"Mock ticket information retrieved for {case_id}"
    }


def mock_request_approval(case_id):
    """Simulate sending an approval request."""
    return {
        "tool": "Mock Approval Handler",
        "status": "pending",
        "message": f"Approval request created for {case_id}"
    }


def mock_deny_request(case_id):
    """Simulate recording a denied request."""
    return {
        "tool": "Mock Security Handler",
        "status": "denied",
        "message": f"Request denied for {case_id}"
    }
