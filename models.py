"""
Data models for Sanjeevani Multispeciality Hospital Operations AI Agent.
Tracking all 8 business operational dimensions specified in the problem statement.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class Patient(BaseModel):
    patient_id: str
    age_group: str # e.g. '0-18', '19-45', '46-65', '65+'
    department: str
    visit_type: str # 'Emergency', 'OPD', 'Inpatient', 'Post-Op'
    status: str # 'Triaged', 'Waiting for Doctor', 'Under Treatment', 'Awaiting Bed', 'Discharge Pending', 'Discharged'

class Appointment(BaseModel):
    appointment_id: str
    doctor: str
    department: str
    datetime: str
    status: str # 'Checked-In', 'In-Consultation', 'Delayed', 'No-Show', 'Cancelled', 'Completed'
    waiting_time: int # in minutes

class Bed(BaseModel):
    bed_id: str
    ward: str # 'Emergency', 'Cardiology Ward 3B', 'General Medicine Ward 2A', 'Orthopedics Ward 4', 'ICU'
    bed_type: str # 'Emergency Resus', 'Observation', 'Step-down Telemetry', 'General Ward', 'ICU Ventilator'
    occupancy: str # 'Occupied', 'Available', 'Cleaning', 'Blocked'
    availability: bool
    admission_discharge_status: str # 'Normal Admission', 'Discharge Order Placed', 'Blocked by Discharge Tasks', 'Vacant'
    patient_id: Optional[str] = None
    blocked_reason: Optional[str] = None

class Staff(BaseModel):
    staff_id: str
    name: str
    role: str # 'Doctor', 'Staff Nurse', 'Ward Clerk', 'Lab Technician', 'Nursing Supervisor'
    department: str
    shift: str # 'Shift A (Morning)', 'Shift B (Evening)', 'Shift C (Night)'
    availability: str # 'On-Duty', 'Short-Staffed', 'On-Call', 'Break'
    workload: int # percentage, e.g. 95%
    assigned_patients: int
    capacity: int

class Diagnostic(BaseModel):
    test_id: str
    test: str # 'Troponin-I STAT', 'CBC STAT', 'Arterial Blood Gas', 'Chest X-Ray', 'CT Head STAT', 'Echo'
    patient_id: str
    department: str # 'Emergency', 'Cardiology', 'General Medicine'
    status: str # 'Sample Collected', 'Processing Delayed', 'Awaiting Pathologist Signoff', 'Completed'
    requested_time: str
    expected_completion: str
    delay_minutes: int
    is_stat: bool = True
    delay_reason: Optional[str] = None

class Admission(BaseModel):
    admission_id: str
    patient_id: str
    admission_time: str
    department: str
    ward: str
    expected_discharge: str
    bed_id: Optional[str] = None
    status: str = "Active"

class Discharge(BaseModel):
    discharge_id: str
    patient_id: str
    bed_id: str
    ward: str
    request_time: str
    pending_tasks: List[str] # e.g. ['Discharge Summary Signoff', 'Pharmacy Medication Dispensing', 'Billing/Insurance Clearance']
    medication_status: str # 'Dispensed', 'Pending Pharmacy Check', 'Awaiting Stock'
    document_status: str # 'Complete', 'Awaiting Resident Signature', 'Awaiting Insurance TPA Approval'
    is_stuck: bool = False
    holding_hours: float = 0.0

class Feedback(BaseModel):
    feedback_id: str
    patient_id: str
    department: str
    complaint: str
    category: str # 'Wait Time', 'Bed Unavailability', 'Communication', 'Discharge Delay'
    severity: str # 'High', 'Critical', 'Medium', 'Low'
    resolution_status: str # 'Escalated', 'Open', 'Investigating', 'Resolved'
    linked_operational_issue: Optional[str] = None

class OperationalSignal(BaseModel):
    signal_id: str
    source_domain: str # 'Beds', 'Diagnostics', 'Discharge', 'Appointments', 'Staff', 'Feedback'
    metric_name: str
    observed_value: str
    threshold: str
    severity: str # 'CRITICAL', 'WARNING', 'INFO'
    impact_description: str

class CausalNode(BaseModel):
    id: str
    label: str
    domain: str
    category: str # 'root_cause', 'intermediate_bottleneck', 'operational_symptom', 'risk'
    description: str
    urgency: str # 'CRITICAL', 'HIGH', 'MEDIUM'

class CausalEdge(BaseModel):
    source: str
    target: str
    label: str
    strength: float # 0.0 to 1.0

class ProblemIssue(BaseModel):
    id: str
    problem_type_code: str # '01' to '08' matching brief
    problem_type_title: str
    department: str
    title: str
    description: str
    urgency_score: int # 1 to 100
    impact_score: int # 1 to 100
    overall_priority: str # 'CRITICAL', 'HIGH', 'MEDIUM', 'LOW'
    signals_connected: List[OperationalSignal]
    root_cause_explanation: str
    recommended_action_id: str

class RecommendedAction(BaseModel):
    action_id: str
    issue_id: str
    title: str
    action_type: str # 'DISCHARGE_EXPEDITE', 'STAT_DIAGNOSTIC_ESCALATION', 'BED_SWAP_REALLOCATION', 'STAFF_SHIFT_REBALANCE', 'DOCTOR_QUEUE_REBALANCING'
    department: str
    description: str
    rationale: str
    simulated_impact: str
    target_entities: List[str]
    status: str = "PENDING_REVIEW" # 'PENDING_REVIEW', 'APPROVED', 'MODIFIED', 'REJECTED', 'EXECUTED'
    reviewer_role: Optional[str] = "Medical Superintendent"
    reviewer_name: Optional[str] = None
    review_notes: Optional[str] = None
    executed_at: Optional[str] = None
    applied_outcome: Optional[str] = None

class ActionReviewRequest(BaseModel):
    action_id: str
    decision: str # 'APPROVE', 'MODIFY_AND_APPROVE', 'REJECT', 'EXECUTE'
    reviewer_role: str # 'Medical Superintendent', 'Nursing Supervisor', 'Operations Duty Officer'
    reviewer_name: str
    notes: Optional[str] = ""
    modified_parameters: Optional[Dict[str, Any]] = None
