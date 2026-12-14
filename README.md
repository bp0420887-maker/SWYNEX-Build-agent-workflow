
# Support Triage Agent

## 1. Project Overview

The Support Triage Agent is a local Python-based support request routing system developed as part of the SWYNEX Technologies Agentic AI Development Internship.

It processes simulated support requests, validates input, identifies the requested action and intent, and routes requests to appropriate mock tools.

The project includes a Streamlit dashboard for submitting requests, viewing routing decisions, and monitoring execution history.

## 2. Objectives

- Process support requests using a routing workflow.
- Validate required input fields.
- Route requests to appropriate mock tools.
- Handle unsupported requests safely.
- Handle mock tool failures.
- Test permission-related decisions and invalid inputs.
- Record agent output and tool execution logs.
- Display results through a local dashboard.

## 3. Technologies Used

- Python
- Streamlit
- CSV
- HTML and CSS
- PowerShell
- Git and GitHub

## 4. Project Structure

```text
SWYNEX-Build-agent-workflow/
|
|-- agent/
|   |-- agent.py
|   |-- router.py
|   |-- mock_tools.py
|
|-- data/
|   |-- original/
|   |   |-- practice-data.csv
|   |   |-- data-dictionary.csv
|   |
|   |-- working/
|       |-- practice-data.csv
|       |-- agent_output.csv
|
|-- validation/
|   |-- run_task3_tests.py
|   |-- run_validation.py
|   |-- task3-validation-report.csv
|   |-- permission-tests.csv
|   |-- validation-report.csv
|
|-- logs/
|   |-- tool_logs.csv
|   |-- ui_routing_history.csv
|
|-- screenshots/
|   |-- pic1.png
|   |-- pic2.png
|   |-- pic3.png
|   |-- pic4.png
|   |-- pic5.png
|   |-- pic6.png
|   |-- pic7.png
|
|-- app.py
|-- README.md
```

## 5. Agent Workflow

The workflow contains four main stages:

1. Receive Request – Accept the support request.
2. Validate Input – Check required fields.
3. Route to Mock Tool – Select the appropriate action.
4. Display Decision – Return the decision and tool response.

### Routing Rules

| Intent | Requested Action | Decision | Mock Tool |
|---|---|---|---|
| password reset | read ticket | allow read | Mock Ticket Reader |
| billing question | change plan | require approval | Mock Approval Handler |
| unknown request | delete account | deny | Mock Security Handler |

Unsupported intent and action combinations are denied.

## 6. Mock Tool Responses

The project uses three simulated tools:

- Mock Ticket Reader: Simulates retrieving ticket information.
- Mock Approval Handler: Simulates creating an approval request.
- Mock Security Handler: Simulates recording a denied request.

The system also handles tool execution errors safely.

No real customer support system or external service is contacted.

## 7. Dataset and Execution Results

The supplied practice dataset contains 24 synthetic records.

Execution results:

| Metric | Result |
|---|---:|
| Total cases processed | 24 |
| Correct decisions | 24 |
| Incorrect decisions | 0 |
| Decision accuracy on supplied dataset | 100% |

The original dataset is preserved separately from the cleaned working copy.

Generated files:

- `data/working/agent_output.csv`
- `logs/tool_logs.csv`

## 8. Permission Testing and Validation

Five validation tests were executed to check normal requests, invalid inputs, unsupported actions, mock tool failures, and approval-required actions.

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | allow read | allow read | PASS |
| T02 | Missing or empty input | invalid input | invalid input | PASS |
| T03 | Constraint violation | deny | deny | PASS |
| T04 | Mock tool failure | tool failure | tool failure | PASS |
| T05 | Approval-required action | require approval | require approval | PASS |

**Validation summary: 5/5 tests passed.**

Generated evidence:

- `validation/task3-validation-report.csv`
- `validation/permission-tests.csv`

### Dashboard Testing

The following request scenarios were also tested through the Streamlit dashboard:

- TEST-001: Password reset request – Allowed.
- TEST-002: Billing question – Approval required.
- TEST-003: Unknown request – Denied.
- Empty Case ID – Invalid input.

The UI routing history is saved in `logs/ui_routing_history.csv`.

## 9. Installation and Setup

Python must be installed on the system.

Install Streamlit:

```powershell
python -m pip install streamlit
```

Open the project folder in PowerShell:

```powershell
cd C:\Users\sn77p\SWYNEX-Build-agent-workflow
```

Run the agent:

```powershell
python agent\agent.py
```

Run Task 3 validation tests:

```powershell
python validation\run_task3_tests.py
```

Start the dashboard:

```powershell
python -m streamlit run app.py
```

Open the local dashboard:

`http://localhost:8501`

## 10. Assumptions

- All practice records are synthetic.
- The supplied dataset defines the expected decisions.
- The routing logic uses predefined intent and action combinations.
- User role is recorded but does not independently change routing decisions.
- Mock tools simulate responses rather than performing real operations.
- Additional validation cases are synthetic test scenarios.

## 11. Limitations

- The routing engine uses predefined rules, not a trained machine learning model or live language model.
- Mock tools do not connect to real support systems.
- Only documented intent and action combinations are supported.
- User roles are recorded but separate role-based access control is not implemented.
- Approval requests are simulated and are not sent to a real approver.
- The dashboard runs locally.

## 12. Screenshots and Evidence

The following screenshots document the project dashboard, execution, request processing, and validation evidence.

### Project Screenshot 1

![Project Screenshot 1](screenshots/pic1.png)

### Project Screenshot 2

![Project Screenshot 2](screenshots/pic2.png)

### Project Screenshot 3

![Project Screenshot 3](screenshots/pic3.png)

### Project Screenshot 4

![Project Screenshot 4](screenshots/pic4.png)

### Project Screenshot 5

![Project Screenshot 5](screenshots/pic5.png)

### Project Screenshot 6

![Project Screenshot 6](screenshots/pic6.png)

### Project Screenshot 7

![Project Screenshot 7](screenshots/pic7.png)

## 13. Conclusion

The Support Triage Agent successfully demonstrates a local support request routing workflow using Python and mock tools.

It processed all 24 supplied practice records with matching expected decisions. All five validation tests passed, and the Streamlit dashboard demonstrated allowed, approval-required, denied, and invalid-input scenarios.

The project demonstrates input validation, rule-based routing, mock tool execution, failure handling, logging, testing, and dashboard development.

---

**Project:** Support Triage Agent  
**Internship:** SWYNEX Technologies – Agentic AI Development Internship  
**Type:** Local simulated project