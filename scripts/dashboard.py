# scripts/dashboard.py - Streamlit management dashboard (lab 14, section 2)
# Run:  pip install -r scripts/requirements.txt && streamlit run scripts/dashboard.py
#
# Six panels split by audience (as in the lab 14 report):
#   Sponsor: 1 milestones, 2 budget, 3 top-5 risks, 6 dependencies
#   Team:    4 flow metrics, 5 DORA
# NOTE: values below are the figures recorded in the lab 14 report (static snapshot).
# Replace the DATA block with API/tracker exports (scripts/dora.py, weekly_status.py) to make it live.
import pandas as pd
import streamlit as st

DATA = {
    "milestones": [("M1 MVP", 100, "done"), ("M2 UAT", 100, "done"), ("M3 Release", 82, "yellow")],
    "budget": {"plan_h": 240, "fact_h": 198, "reserve_h": 36, "reserve_used_h": 29},
    "risks": [
        ("R-05", "Information-security requirement", "triggered"),
        ("R-02", "2GIS API limit", "open"),
        ("R-01", "DB connection pool", "open"),
        ("R-08", "AI model drift", "open"),
        ("R-04", "Sabotage / resistance to change", "open"),
    ],
    "flow": {"throughput_per_week": [5, 6, 7, 5, 6, 7], "cycle_p85_days": 4.2, "avg_wip": 2.4},
    "dora": {"deploys_per_week": 2.5, "lead_time_h": 4.2, "cfr_pct": 16.7, "mttr_min": 110},
    "deps": [  # docs/dependency-map/dependencies.json (lab 5)
        ("D-01 2GIS", "confirmed"), ("D-02 Supabase", "confirmed"), ("D-03 Apple Developer / TestFlight", "confirmed"),
        ("D-05 Real order log from the customer", "waiting"), ("D-04 Information security approval", "overdue"),
    ],
}

st.set_page_config(page_title="LogisticsApp Dashboard", layout="wide")
st.title("LogisticsApp - project dashboard")
view = st.sidebar.radio("Audience:", ["Sponsor", "Team", "All panels"])

def sponsor():
    st.subheader("1. Milestones")
    cols = st.columns(len(DATA["milestones"]))
    for c, (name, pct, state) in zip(cols, DATA["milestones"]):
        c.metric(name, f"{pct} %", state)
        c.progress(pct / 100)
    b = DATA["budget"]
    st.subheader("2. Budget plan / fact")
    c1, c2 = st.columns(2)
    c1.metric("Hours fact / plan", f"{b['fact_h']} / {b['plan_h']}")
    c2.metric("Risk reserve used", f"{b['reserve_used_h']} / {b['reserve_h']} h", f"{b['reserve_h'] - b['reserve_used_h']} h left")
    st.subheader("3. Top-5 risks")
    st.table(pd.DataFrame(DATA["risks"], columns=["ID", "Risk", "Status"]))
    st.subheader("6. External dependencies")
    st.table(pd.DataFrame(DATA["deps"], columns=["Dependency", "Status"]))

def team():
    f, d = DATA["flow"], DATA["dora"]
    st.subheader("4. Flow metrics")
    c1, c2, c3 = st.columns(3)
    c1.metric("Cycle time p85", f"{f['cycle_p85_days']} days")
    c2.metric("Average WIP", f["avg_wip"])
    c3.metric("Throughput (last week)", f["throughput_per_week"][-1])
    st.bar_chart(pd.DataFrame({"throughput": f["throughput_per_week"]}))
    st.subheader("5. DORA metrics")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Deployment frequency", f"{d['deploys_per_week']} / week")
    c2.metric("Lead time", f"{d['lead_time_h']} h")
    c3.metric("Change failure rate", f"{d['cfr_pct']} %", "target: 4 %", delta_color="off")
    c4.metric("MTTR", f"{d['mttr_min']} min", "target: 15 min", delta_color="off")

if view in ("Sponsor", "All panels"):
    sponsor()
if view in ("Team", "All panels"):
    team()
