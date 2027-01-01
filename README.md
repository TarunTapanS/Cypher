# Sanjeevani Multispeciality Hospital - Operations AI Agent
## "The Blocked Bed" - Real-Time Cross-Department Bottleneck Detector & Governance Command Center

### Problem Statement Summary
**Hospital:** Sanjeevani Multispeciality Hospital (Multi-department)  
**Inquiry from Dr. Suresh Iyer (Medical Superintendent):**  
> *"We have screens for everything: beds, appointments, labs, discharges, rosters, complaints. Each one tells me something is late. None of them tell me why the emergency department is backed up today... What hospital operations need my attention today, and what should we do?"*

---

### Key Requirements Delivered
1. **Dashboard Highlighting Departments Needing Attention:** Real-time visual status cards & floor heatmaps covering Emergency, Cardiology, General Medicine, Intensive Care Unit, Diagnostics, and Admin.
2. **Ranks Issues by Urgency and Impact:** Transparent scoring engine calculating acute wait times, safety risk, and downstream gridlock.
3. **Spots All 8 Brief Problem Types:**
   - 01: Departments/slots with unusually long waits
   - 02: Bed shortages, idle beds, or beds in wrong ward
   - 03: Overloaded doctors next to spare capacity elsewhere
   - 04: Tests and reports holding up patient movement
   - 05: Discharges stuck on pending tasks
   - 06: Cancellations, no-shows and overloaded slots
   - 07: Complaints tracing back to an operational problem
   - 08: Situations needing escalation to the right team
4. **Recommends Actions & Simulated Relief Queue:** Actionable interventions (`ACT-01` to `ACT-05`) with live state mutation simulating real-time operational unblocking.
5. **Explains Causes by Connecting Signals, Not by Listing KPIs:** Interactive Causal Network connecting upstream administrative/lab delays directly to emergency gridlock and patient grievances.
6. **Human-in-the-Loop Review Desk:** Dedicated authorization desk with reviewer role credentials, notes, modify/approve/reject/execute workflows, and an immutable audit trail.

---

### Project Architecture
```
sanjeevani_ops/
├── app.py              # FastAPI server, REST API endpoints, static file mounting
├── causal_engine.py    # Operations cross-signal correlation engine & simulation logic
├── models.py           # Pydantic data schemas for all 8 tracking dimensions
├── sample_data.py      # Baseline morning gridlock scenario dataset
├── static/
│   └── index.html      # High-performance glassmorphism command center UI
└── README.md           # Documentation and guide
```

---

### How to Run
1. Start the server:
   ```bash
   python -m uvicorn app:app --host 127.0.0.1 --port 8000
   ```
2. Open your web browser:
   ```
   http://127.0.0.1:8000
   ```
3. Use the interactive controls:
   - **Root Cause & Causal Flow Tab:** Explore how discharge paperwork and lab delays cascade into gridlock.
   - **Review Desk Tab:** Review actions as Dr. Suresh Iyer (Medical Superintendent), Sr. Nurse Mary, or Operations Duty Officer.
   - **Approve & Execute:** Watch the blocked beds clear, triage wait times drop from 142m to 48m, and patient grievances resolve instantly!
