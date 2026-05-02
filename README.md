# Autonomous Sales Monitoring Agent

## Overview
This project is a simple **agent-based system** that monitors sales data in real time, detects unusual patterns, and provides possible reasons behind them.

Instead of just showing numbers, it behaves like a **basic intelligent assistant** that:
- Tracks sales continuously  
- Detects anomalies  
- Explains possible causes  

---

##  Key Features

###  Live Monitoring
- Simulates real-time sales data
- Updates automatically every few seconds

### Risk Detection
Classifies sales behavior into:
- 🟢 Low → Normal  
- 🟡 Medium → Moderate decline  
- 🔴 High → Sudden or critical drop  

---

Agentic AI project for anomaly detection, incident memory,
self-correction and autonomous monitoring.

### Tech:
- Python
- FastAPI
- Streamlit

---

###  Root Cause Analysis
Provides simple explanations for anomalies using rule-based logic.

**Examples:**
- Sudden drop → Possible system issue  
- Gradual decline → Demand or pricing issue  
- Spike → Promotion or seasonal effect  

---

###  Alert System
- Logs incidents with timestamps  
- Maintains recent alert history  
- Displays alert timeline  

---

###  Stateful Memory
- Tracks recent sales (rolling window)  
- Stores risk history  
- Maintains alerts using efficient data structures  

---

###  Agent-Based Design
Simulates a multi-agent system:
- **Monitoring Agent** → Tracks sales  
- **Analysis Agent** → Performs root cause reasoning  
- **Action Agent** → (Planned for future)  

---

##  Tech Stack
- Python  
- Streamlit  
- Pandas  

---

##  Live Demo
👉 https://autonomous-sales-monitoring-agent.streamlit.app/

##  GitHub Repo
👉 https://github.com/ShubhamKalsekar/autonomous-sales-monitoring-agent

---

##  Real-World Use Cases

###  E-commerce
- Detect drop in sales instantly  
- Identify possible issues (traffic, pricing, bugs)

###  Trading / Finance
- Monitor unusual patterns in real time  

###  Supply Chain
- Detect sudden demand changes  

###  Business Intelligence
- Move from static dashboards → intelligent monitoring  

---

##  Limitations
- Uses simulated data  
- Rule-based reasoning (not ML yet)  
- No automated actions implemented  

---

##  Future Scope
- Multi-agent collaboration  
- ML-based root cause analysis  
- Agent copilot (human-in-the-loop)  
- Auto-action system (self-healing systems)  

---

##  Final Note
This project is a **small step toward building intelligent systems** that don’t just display data — but understand and act on it.
