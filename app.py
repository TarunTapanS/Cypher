"""
FastAPI Server for Sanjeevani Multispeciality Hospital Operations AI Agent ("The Blocked Bed").
Exposes REST APIs for hospital operational state, cross-department causal analysis,
human-in-the-loop review workflow, audit log, and serves the high-performance front-end dashboard.
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Dict, Any, Optional

from sample_data import get_fresh_hospital_data
from causal_engine import OperationsCausalEngine

app = FastAPI(
    title="Sanjeevani Multispeciality Hospital - Operations AI Agent",
    description="Cross-department operational bottleneck detector and human-in-the-loop action recommendation engine",
    version="2.0.0"
)

# Enable CORS for flexible integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global State Container
current_hospital_data = get_fresh_hospital_data()
engine = OperationsCausalEngine(current_hospital_data)

class ReviewPayload(BaseModel):
    action_id: str
    decision: str  # 'APPROVE', 'MODIFY_AND_APPROVE', 'REJECT', 'EXECUTE'
    reviewer_role: str = "Medical Superintendent"
    reviewer_name: str = "Dr. Suresh Iyer"
    notes: Optional[str] = ""
    modified_parameters: Optional[Dict[str, Any]] = None

@app.get("/api/state")
def get_state():
    """Returns the full raw state of all 8 hospital operational dimensions."""
    return current_hospital_data

@app.get("/api/analyze")
def run_analysis():
    """Runs the cross-signal causal engine and returns ranked bottlenecks, causal graph, and recommendations."""
    return engine.run_analysis()

@app.get("/api/recommendations")
def get_recommendations():
    """Returns the current list of recommended operational actions and their review status."""
    analysis = engine.run_analysis()
    return analysis.get("recommendations", [])

@app.post("/api/action/review")
def review_action(payload: ReviewPayload):
    """
    Human-in-the-loop review gate.
    Authorized staff can Approve, Modify, Reject, or Execute recommended actions.
    """
    result = engine.review_action(payload.dict())
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("message"))
    return result

@app.post("/api/action/execute/{action_id}")
def execute_action_shortcut(action_id: str, reviewer_name: str = "Dr. Suresh Iyer", reviewer_role: str = "Medical Superintendent"):
    """Quick execution endpoint for authorized staff."""
    payload = {
        "action_id": action_id,
        "decision": "EXECUTE",
        "reviewer_role": reviewer_role,
        "reviewer_name": reviewer_name,
        "notes": "Direct execution via Operations Command Center"
    }
    result = engine.review_action(payload)
    if not result.get("success"):
        raise HTTPException(status_code=400, detail=result.get("message"))
    return result

@app.get("/api/audit-trail")
def get_audit_trail():
    """Returns immutable log of all reviewed and executed actions with reviewer credentials."""
    return engine.audit_log

@app.post("/api/reset")
def reset_scenario():
    """Resets the hospital operational data back to the original morning gridlock state."""
    global current_hospital_data, engine
    current_hospital_data = get_fresh_hospital_data()
    engine = OperationsCausalEngine(current_hospital_data)
    return {"message": "Hospital state successfully reset to Morning Gridlock baseline scenario."}

@app.post("/api/simulate-step")
def simulate_step():
    """Simulates 15 minutes of hospital activity."""
    # Increment wait times for patients currently waiting
    for a in current_hospital_data["appointments"]:
        if a["status"] == "Delayed":
            a["waiting_time"] += 15
    for d in current_hospital_data["diagnostics"]:
        if d["status"] != "Completed":
            d["delay_minutes"] += 15
    return {"message": "Simulated 15 minutes advancement in hospital operations.", "analysis": engine.run_analysis()}

# Serve Static UI
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
def serve_index():
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        with open(index_file, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse(content="<h1>Sanjeevani Ops Dashboard loading...</h1>")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
