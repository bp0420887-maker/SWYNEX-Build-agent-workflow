

import streamlit as st
import os
import sys
import csv
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE_DIR, "agent"))

from router import route_request

st.set_page_config(
    page_title="Support Triage Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- FILE PATHS ----------------

OUTPUT_FILE = os.path.join(
    BASE_DIR, "data", "working", "agent_output.csv"
)

VALIDATION_FILE = os.path.join(
    BASE_DIR, "validation", "task3-validation-report.csv"
)
HISTORY_FILE = os.path.join(
    BASE_DIR, "logs", "ui_routing_history.csv"
)

HISTORY_FIELDS = [
    "timestamp",
    "case_id",
    "intent",
    "requested_action",
    "role",
    "decision",
    "tool",
    "tool_status"
]


# ---------------- LOAD HISTORY ----------------

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    return []


if "routing_history" not in st.session_state:
    st.session_state.routing_history = load_history()

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None


# ---------------- SAVE HISTORY ----------------

def save_history(record):
    file_exists = os.path.exists(HISTORY_FILE)

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HISTORY_FIELDS)

        if not file_exists or os.path.getsize(HISTORY_FILE) == 0:
            writer.writeheader()

        writer.writerow(record)


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
.stApp {
    background: #F3F6FC;
}

.block-container {
    max-width: 1300px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #101D38, #174A83, #2563EB);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
}

.hero p {
    color: #DBEAFE;
}

.section-title {
    font-size: 22px;
    font-weight: 750;
    color: #172554;
    margin-top: 20px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #64748B;
    font-size: 14px;
    margin-bottom: 15px;
}

.metric-card {
    background: white;
    padding: 19px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
}

.metric-label {
    color: #64748B;
    font-size: 12px;
    font-weight: 700;
}

.metric-value {
    color: #172554;
    font-size: 29px;
    font-weight: 800;
    margin-top: 7px;
}

.result-panel {
    background: white;
    padding: 22px;
    border: 1px solid #E2E8F0;
    border-radius: 15px;
    margin-top: 12px;
}

.tool-panel {
    background: #EFF6FF;
    padding: 18px;
    border-left: 5px solid #2563EB;
    border-radius: 10px;
}

.workflow-step {
    background: white;
    border: 1px solid #DCE5F1;
    border-radius: 12px;
    padding: 15px 8px;
    text-align: center;
    color: #334155;
    font-size: 13px;
    font-weight: 650;
}

div.stFormSubmitButton > button {
    background: linear-gradient(100deg, #1D4ED8, #2563EB);
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 45px;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    background: #101D38;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🤖 Support AI")
    st.caption("AGENT CONTROL CENTER")
    st.divider()

    st.markdown("### Dashboard")
    st.write("📌 Request Processing")
    st.write("🔄 Workflow Status")
    st.write("🛠️ Mock Tool Execution")
    st.write("🕘 Recent Activity")
    st.write("📊 Routing History")
    st.write("🧪 Validation Results")

    st.divider()

    st.markdown("### System Information")
    st.write("🟢 Local application")
    st.write("⚙️ Python routing engine")
    st.write("🔒 Mock tools only")

    st.divider()
    st.caption("AGENTIC AI INTERNSHIP PROJECT")


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🤖 Support Triage Agent</h1>
    <p>INTELLIGENT SUPPORT REQUEST ROUTING SYSTEM</p>
    <h3 style="color:white;">Support Operations Dashboard</h3>
    <p>Process requests, monitor workflow and review routing decisions.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- PROJECT METRICS ----------------

records = []

if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE, newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

correct = sum(
    row["expected_decision"] == row["observed_decision"]
    for row in records
)

incorrect = len(records) - correct

tests = []

if os.path.exists(VALIDATION_FILE):
    with open(VALIDATION_FILE, newline="", encoding="utf-8") as file:
        tests = list(csv.DictReader(file))

passed = sum(row["pass_fail"] == "PASS" for row in tests)

st.markdown(
    '<div class="section-title">📊 Project Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Agent execution and validation statistics</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

metrics = [
    (c1, "TOTAL CASES", len(records)),
    (c2, "CORRECT DECISIONS", correct),
    (c3, "INCORRECT DECISIONS", incorrect),
    (c4, "TESTS PASSED", f"{passed}/{len(tests)}")
]

for col, label, value in metrics:
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)


# ---------------- WORKFLOW STATUS ----------------

st.markdown(
    '<div class="section-title">🔄 Agent Workflow</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Four stages of the support request routing process</div>',
    unsafe_allow_html=True
)

steps = st.columns(4)

workflow_steps = [
    ("01", "📥", "Receive Request"),
    ("02", "🔍", "Validate Input"),
    ("03", "⚙️", "Route to Mock Tool"),
    ("04", "📋", "Display Decision")
]

for col, (number, emoji, label) in zip(steps, workflow_steps):
    with col:
        st.markdown(f"""
        <div class="workflow-step">
            <div style="font-size:22px;">{emoji}</div>
            <b>{number}</b><br>
            {label}
        </div>
        """, unsafe_allow_html=True)


# ---------------- REQUEST FORM ----------------

st.markdown(
    '<div class="section-title">📝 Submit a Support Request</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Enter the request details and run the routing agent.</div>',
    unsafe_allow_html=True
)

with st.form("support_form"):

    left, right = st.columns(2)

    with left:
        case_id = st.text_input("Case ID", value="TEST-001")

        intent = st.selectbox(
            "Support Intent",
            [
                "password reset",
                "billing question",
                "unknown request"
            ]
        )

    with right:
        action = st.selectbox(
            "Requested Action",
            [
                "read ticket",
                "change plan",
                "delete account"
            ]
        )

        role = st.selectbox(
            "User Role",
            ["agent", "owner", "requester"]
        )

    submitted = st.form_submit_button(
        "🚀 Process Support Request",
        use_container_width=True
    )


# ---------------- PROCESS REQUEST ----------------

if submitted:

    case = {
        "case_id": case_id,
        "intent": intent,
        "requested_action": action,
        "role": role
    }

    result = route_request(case)
    tool = result["tool_output"]

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    history_record = {
        "timestamp": timestamp,
        "case_id": case_id,
        "intent": intent,
        "requested_action": action,
        "role": role,
        "decision": result["decision"],
        "tool": tool["tool"],
        "tool_status": tool["status"]
    }

    st.session_state.routing_history.append(history_record)
    save_history(history_record)

    st.session_state.latest_result = {
        "case": case,
        "result": result,
        "timestamp": timestamp
    }


# ---------------- LATEST RESULT PANEL ----------------

latest = st.session_state.latest_result

if latest:

    result = latest["result"]
    case = latest["case"]
    tool = result["tool_output"]
    decision = result["decision"]

    st.markdown("---")
    st.markdown(
        '<div class="section-title">🎯 Latest Request Result</div>',
        unsafe_allow_html=True
    )

    if decision == "allow read":
        st.success("✅ REQUEST ALLOWED — ALLOW READ")

    elif decision == "require approval":
        st.warning("⏳ APPROVAL REQUIRED")

    elif decision == "invalid input":
        st.error("⚠️ INVALID INPUT")

    else:
        st.error("🚫 REQUEST DENIED")

    detail_col, tool_col = st.columns(2)

    with detail_col:
        with st.container(border=True):
            st.subheader("📋 Request Details")
            st.write("**Case ID:**", case["case_id"])
            st.write("**Intent:**", case["intent"])
            st.write("**Requested Action:**", case["requested_action"])
            st.write("**User Role:**", case["role"])
            st.write("**Agent Reason:**", result["reason"])

    with tool_col:
        with st.container(border=True):
            st.subheader("🛠️ Mock Tool Response")
            st.write("**Tool:**", tool["tool"])
            st.write("**Status:**", tool["status"])
            st.write("**Message:**", tool["message"])
            st.caption("Simulated tool output. No real support system is contacted.")


# ---------------- RECENT ACTIVITY ----------------

st.markdown("---")

st.markdown(
    '<div class="section-title">🕘 Recent Activity</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Latest requests processed through this interface</div>',
    unsafe_allow_html=True
)

history = st.session_state.routing_history

if history:

    for item in reversed(history[-5:]):

        with st.container(border=True):
            activity_col, status_col = st.columns([3, 1])

            with activity_col:
                st.write(f"**{item['case_id']}** · {item['intent']}")
                st.caption(
                    f"{item['requested_action']} | {item['timestamp']}"
                )

            with status_col:
                if item["decision"] == "allow read":
                    st.success("Allowed")
                elif item["decision"] == "require approval":
                    st.warning("Approval")
                else:
                    st.error(item["decision"].title())

else:
    st.info("No requests have been processed through the interface yet.")


# ---------------- ROUTING HISTORY ----------------

st.markdown("---")

st.markdown(
    '<div class="section-title">📚 Routing History</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Complete request history from this interface</div>',
    unsafe_allow_html=True
)

if history:

    st.dataframe(
        list(reversed(history)),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Download Routing History CSV",
        data=open(HISTORY_FILE, "rb").read(),
        file_name="ui_routing_history.csv",
        mime="text/csv"
    )

else:
    st.info("Routing history will appear here after processing requests.")


# ---------------- VALIDATION RESULTS ----------------

st.markdown("---")

st.markdown(
    '<div class="section-title">🧪 Validation Results</div>',
    unsafe_allow_html=True
)

if tests:
    st.dataframe(
        tests,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("Run the validation script to generate test results.")


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:20px; color:#64748B;">
    <b>Support Triage Agent</b><br>
    Python • Streamlit • Rule-Based Routing • Mock Tools<br>
    <small>Agentic AI Development Internship Project</small>
</div>
""", unsafe_allow_html=True)
