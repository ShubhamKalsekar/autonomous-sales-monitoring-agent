# -Root Cause Agent Integration

import streamlit as st
from streamlit_autorefresh import st_autorefresh
import pandas as pd
import random
from datetime import datetime
from collections import deque

# -----------------------------
# CONFIG
# -----------------------------
st.set_page_config(page_title="Autonomous Sales Monitoring Agent", layout="wide")

# -----------------------------
# MEMORY
# -----------------------------
if "sales_feed" not in st.session_state:
    st.session_state.sales_feed = deque(maxlen=30)

if "alerts" not in st.session_state:
    st.session_state.alerts = deque(maxlen=20)

if "risk_history" not in st.session_state:
    st.session_state.risk_history = []

# -----------------------------
# REFRESH
# -----------------------------
st_autorefresh(interval=5000, key="refresh")

# -----------------------------
# LIVE DATA SIMULATION
# -----------------------------
def generate_sales():
    value = random.randint(300, 700)

    # simulate anomaly
    if random.random() < 0.2:
        value = random.randint(120, 250)

    st.session_state.sales_feed.append({
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "sales": value
    })


generate_sales()

df = pd.DataFrame(list(st.session_state.sales_feed))

# -----------------------------
# RISK DETECTION
# -----------------------------
def detect_risk(data):
    if len(data) < 2:
        return "Low", "Bootstrapping"

    latest = data.sales.iloc[-1]
    prev = data.sales.iloc[-2]
    avg = data.sales.mean()

    drop = ((prev - latest) / prev) * 100 if prev != 0 else 0

    if latest < avg * 0.75 or drop > 20:
        return "High", "Sales anomaly detected"
    elif drop > 10:
        return "Medium", "Moderate decline"

    return "Low", "Sales stable"


# -----------------------------
# ROOT CAUSE AGENT 
# -----------------------------
def root_cause_agent(data):
    if len(data) < 3:
        return "Insufficient data"

    latest = data.sales.iloc[-1]
    prev = data.sales.iloc[-2]
    avg = data.sales.mean()

    drop = ((prev - latest) / prev) * 100 if prev != 0 else 0

    # RULE-BASED REASONING
    if latest < avg * 0.6:
        return "Severe drop → Possible traffic loss or external issue"

    if drop > 30:
        return "Sudden drop → Possible system glitch or outage"

    if drop > 15:
        return "Gradual decline → Possible pricing or demand issue"

    if latest > avg * 1.3:
        return "Sales spike → Possible promotion or seasonal effect"

    return "Normal variation"


risk, observation = detect_risk(df)
cause = root_cause_agent(df)

st.session_state.risk_history.append(risk)

# -----------------------------
# ALERT TIMELINE
# -----------------------------
if risk == "High":
    st.session_state.alerts.appendleft(f"{datetime.now().strftime('%H:%M:%S')} | HIGH → {cause}")
elif risk == "Medium":
    st.session_state.alerts.appendleft(f"{datetime.now().strftime('%H:%M:%S')} | MEDIUM → {cause}")

# -----------------------------
# UI
# -----------------------------
st.title("Autonomous Sales Monitoring Agent")

# Risk color
if risk == "High":
    st.markdown("## 🔴 Risk Level: HIGH")
elif risk == "Low":
    st.markdown("## 🟢 Risk Level: LOW")
else:
    st.markdown("## Risk Level: MEDIUM")

st.write(f"Observation: {observation}")

# NEW: ROOT CAUSE DISPLAY
st.subheader("Root Cause Analysis")
st.info(cause)

# Metrics
c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Current Sales", int(df.sales.iloc[-1]))

with c2:
    st.metric("Average Sales", round(df.sales.mean(), 2))

with c3:
    st.metric("Incidents Logged", len(st.session_state.alerts))

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Live Sales Trend")
    st.line_chart(df[["sales"]])

with right:
    st.subheader("Risk Distribution")
    risks = pd.Series(st.session_state.risk_history).value_counts()
    if len(risks) > 0:
        st.bar_chart(risks)

# Table
st.subheader("Live Sales Feed")
html_table = df.to_html(index=False)

st.markdown(f"""
<div style="height:220px; overflow-y:auto; border:1px solid #ccc; padding:10px; border-radius:12px;">
{html_table}
</div>
""", unsafe_allow_html=True)

# Timeline
st.subheader("Agent Alert Timeline")
if len(st.session_state.alerts) == 0:
    st.info("No alerts yet")
else:
    for item in list(st.session_state.alerts)[:8]:
        st.warning(item)

# Agent Panel
st.subheader("Agent Status Panel")
col1, col2, col3 = st.columns(3)

with col1:
    st.success("Monitoring Agent\nStatus: Active")

with col2:
    st.info("Analysis Agent\nStatus: Root Cause Active")

with col3:
    st.error("Action Agent\nStatus: Standby")

# END
