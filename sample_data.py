"""
Sample data for Sanjeevani Multispeciality Hospital - "The Blocked Bed" scenario.
Accurately reproduces the exact morning situation described by Dr. Suresh Iyer:
- Emergency department wait time jumped (142 mins).
- 5 beds occupied, 2 are blocked by discharges waiting on paperwork/pharmacy.
- Several lab reports are late (STAT Troponin, CBC).
- Shift B is short-staffed (only 2 out of 5 nurses).
- Imbalance across departments (Cardiology has idle beds, OPD doctor load skew).
"""

from typing import Dict, Any
from copy import deepcopy

INITIAL_HOSPITAL_DATA: Dict[str, Any] = {
    "patients": [
        {"patient_id": "P-101", "age_group": "46-65", "department": "Emergency", "visit_type": "Emergency", "status": "Under Treatment (Awaiting STAT Lab)"},
        {"patient_id": "P-102", "age_group": "65+", "department": "Emergency", "visit_type": "Emergency", "status": "Discharge Pending (Paperwork Stuck)"},
        {"patient_id": "P-103", "age_group": "19-45", "department": "Emergency", "visit_type": "Emergency", "status": "Under Treatment (Awaiting Ultrasound)"},
        {"patient_id": "P-104", "age_group": "19-45", "department": "Emergency", "visit_type": "Emergency", "status": "Under Treatment (Fracture Splinting)"},
        {"patient_id": "P-105", "age_group": "46-65", "department": "Emergency", "visit_type": "Emergency", "status": "Discharge Pending (Pharmacy Stuck)"},
        {"patient_id": "P-106", "age_group": "65+", "department": "Emergency", "visit_type": "Emergency", "status": "Waiting in Triage (Wait: 142m)"},
        {"patient_id": "P-107", "age_group": "19-45", "department": "Emergency", "visit_type": "Emergency", "status": "Waiting in Triage (Wait: 118m)"},
        {"patient_id": "P-108", "age_group": "46-65", "department": "Emergency", "visit_type": "Emergency", "status": "Waiting in Triage (Wait: 95m)"},
        {"patient_id": "P-109", "age_group": "0-18", "department": "Emergency", "visit_type": "Emergency", "status": "Waiting in Triage (Wait: 75m)"},
        {"patient_id": "P-110", "age_group": "19-45", "department": "Emergency", "visit_type": "Emergency", "status": "Waiting in Triage (Wait: 60m)"},
        
        {"patient_id": "P-201", "age_group": "46-65", "department": "Cardiology", "visit_type": "Inpatient", "status": "Under Treatment"},
        {"patient_id": "P-202", "age_group": "65+", "department": "Cardiology", "visit_type": "Inpatient", "status": "Under Treatment"},
        {"patient_id": "P-203", "age_group": "46-65", "department": "Cardiology", "visit_type": "Inpatient", "status": "Under Treatment"},
        
        {"patient_id": "P-301", "age_group": "19-45", "department": "General Medicine", "visit_type": "OPD", "status": "Waiting for Doctor (Wait: 85m)"},
        {"patient_id": "P-302", "age_group": "46-65", "department": "General Medicine", "visit_type": "OPD", "status": "Waiting for Doctor (Wait: 70m)"},
        {"patient_id": "P-303", "age_group": "19-45", "department": "General Medicine", "visit_type": "OPD", "status": "Waiting for Doctor (Wait: 55m)"},
        {"patient_id": "P-304", "age_group": "65+", "department": "General Medicine", "visit_type": "OPD", "status": "Waiting for Doctor (Wait: 40m)"},
        {"patient_id": "P-305", "age_group": "19-45", "department": "General Medicine", "visit_type": "OPD", "status": "Waiting for Doctor (Wait: 10m)"},
        
        {"patient_id": "P-401", "age_group": "46-65", "department": "Orthopedics", "visit_type": "Inpatient", "status": "Post-Op Recovery"},
        {"patient_id": "P-402", "age_group": "19-45", "department": "Orthopedics", "visit_type": "Inpatient", "status": "Post-Op Recovery"},
        
        {"patient_id": "P-501", "age_group": "65+", "department": "ICU", "visit_type": "Inpatient", "status": "Critical Care"},
        {"patient_id": "P-502", "age_group": "46-65", "department": "ICU", "visit_type": "Inpatient", "status": "Critical Care"},
        {"patient_id": "P-503", "age_group": "65+", "department": "ICU", "visit_type": "Inpatient", "status": "Step-down Candidate"}
    ],
    
    "beds": [
        {"bed_id": "ED-01", "ward": "Emergency", "bed_type": "Resus/Acute", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-101", "blocked_reason": "Patient awaiting delayed STAT Troponin result to determine ICU transfer"},
        {"bed_id": "ED-02", "ward": "Emergency", "bed_type": "Observation", "occupancy": "Blocked", "availability": False, "admission_discharge_status": "Blocked by Discharge Tasks", "patient_id": "P-102", "blocked_reason": "Clinically discharged at 07:45. Stuck for 3h 15m waiting for TPA Insurance clearance and Resident Summary signoff"},
        {"bed_id": "ED-03", "ward": "Emergency", "bed_type": "Observation", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-103", "blocked_reason": "Awaiting Ultrasound Report"},
        {"bed_id": "ED-04", "ward": "Emergency", "bed_type": "Acute", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-104", "blocked_reason": "Splinting & Ortho consult"},
        {"bed_id": "ED-05", "ward": "Emergency", "bed_type": "Observation", "occupancy": "Blocked", "availability": False, "admission_discharge_status": "Blocked by Discharge Tasks", "patient_id": "P-105", "blocked_reason": "Clinically discharged at 08:15. Stuck for 2h 45m waiting for Hospital Pharmacy take-home inhalers"},
        
        {"bed_id": "CARD-01", "ward": "Cardiology Ward 3B", "bed_type": "Telemetry", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-201", "blocked_reason": None},
        {"bed_id": "CARD-02", "ward": "Cardiology Ward 3B", "bed_type": "Telemetry", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-202", "blocked_reason": None},
        {"bed_id": "CARD-03", "ward": "Cardiology Ward 3B", "bed_type": "Step-down", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-203", "blocked_reason": None},
        {"bed_id": "CARD-04", "ward": "Cardiology Ward 3B", "bed_type": "Telemetry", "occupancy": "Available", "availability": True, "admission_discharge_status": "Vacant", "patient_id": None, "blocked_reason": None},
        {"bed_id": "CARD-05", "ward": "Cardiology Ward 3B", "bed_type": "Step-down", "occupancy": "Available", "availability": True, "admission_discharge_status": "Vacant", "patient_id": None, "blocked_reason": None},
        {"bed_id": "CARD-06", "ward": "Cardiology Ward 3B", "bed_type": "Step-down", "occupancy": "Available", "availability": True, "admission_discharge_status": "Vacant", "patient_id": None, "blocked_reason": None},
        
        {"bed_id": "GM-01", "ward": "General Medicine Ward 2A", "bed_type": "General Ward", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-310", "blocked_reason": None},
        {"bed_id": "GM-02", "ward": "General Medicine Ward 2A", "bed_type": "General Ward", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-311", "blocked_reason": None},
        {"bed_id": "GM-03", "ward": "General Medicine Ward 2A", "bed_type": "General Ward", "occupancy": "Blocked", "availability": False, "admission_discharge_status": "Blocked by Discharge Tasks", "patient_id": "P-312", "blocked_reason": "Billing reconciliation pending"},
        {"bed_id": "GM-04", "ward": "General Medicine Ward 2A", "bed_type": "General Ward", "occupancy": "Available", "availability": True, "admission_discharge_status": "Vacant", "patient_id": None, "blocked_reason": None},
        
        {"bed_id": "ORTHO-01", "ward": "Orthopedics Ward 4", "bed_type": "Post-Op", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-401", "blocked_reason": None},
        {"bed_id": "ORTHO-02", "ward": "Orthopedics Ward 4", "bed_type": "Post-Op", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-402", "blocked_reason": None},
        {"bed_id": "ORTHO-03", "ward": "Orthopedics Ward 4", "bed_type": "General Ward", "occupancy": "Available", "availability": True, "admission_discharge_status": "Vacant", "patient_id": None, "blocked_reason": None},
        
        {"bed_id": "ICU-01", "ward": "Intensive Care Unit", "bed_type": "Ventilator", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-501", "blocked_reason": None},
        {"bed_id": "ICU-02", "ward": "Intensive Care Unit", "bed_type": "Ventilator", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-502", "blocked_reason": None},
        {"bed_id": "ICU-03", "ward": "Intensive Care Unit", "bed_type": "High Dependency", "occupancy": "Occupied", "availability": False, "admission_discharge_status": "Normal Admission", "patient_id": "P-503", "blocked_reason": None},
        {"bed_id": "ICU-04", "ward": "Intensive Care Unit", "bed_type": "High Dependency", "occupancy": "Available", "availability": True, "admission_discharge_status": "Vacant", "patient_id": None, "blocked_reason": None}
    ],
    
    "appointments": [
        {"appointment_id": "APT-01", "doctor": "Dr. Ramesh Mehta", "department": "General Medicine", "datetime": "10:00 AM", "status": "Delayed", "waiting_time": 95},
        {"appointment_id": "APT-02", "doctor": "Dr. Ramesh Mehta", "department": "General Medicine", "datetime": "10:15 AM", "status": "Delayed", "waiting_time": 80},
        {"appointment_id": "APT-03", "doctor": "Dr. Ramesh Mehta", "department": "General Medicine", "datetime": "10:30 AM", "status": "Delayed", "waiting_time": 65},
        {"appointment_id": "APT-04", "doctor": "Dr. Ramesh Mehta", "department": "General Medicine", "datetime": "10:45 AM", "status": "Delayed", "waiting_time": 50},
        {"appointment_id": "APT-05", "doctor": "Dr. Ramesh Mehta", "department": "General Medicine", "datetime": "11:00 AM", "status": "Delayed", "waiting_time": 35},
        {"appointment_id": "APT-06", "doctor": "Dr. Ramesh Mehta", "department": "General Medicine", "datetime": "11:15 AM", "status": "Waiting", "waiting_time": 20},
        
        {"appointment_id": "APT-07", "doctor": "Dr. Sunita Rao", "department": "General Medicine", "datetime": "10:30 AM", "status": "In-Consultation", "waiting_time": 10},
        {"appointment_id": "APT-08", "doctor": "Dr. Sunita Rao", "department": "General Medicine", "datetime": "10:45 AM", "status": "No-Show", "waiting_time": 0},
        {"appointment_id": "APT-09", "doctor": "Dr. Sunita Rao", "department": "General Medicine", "datetime": "11:00 AM", "status": "Cancelled", "waiting_time": 0},
        {"appointment_id": "APT-10", "doctor": "Dr. Sunita Rao", "department": "General Medicine", "datetime": "11:15 AM", "status": "Available Slot", "waiting_time": 0},
        
        {"appointment_id": "APT-11", "doctor": "Dr. Anand Sen", "department": "Cardiology", "datetime": "10:15 AM", "status": "Completed", "waiting_time": 15},
        {"appointment_id": "APT-12", "doctor": "Dr. Anand Sen", "department": "Cardiology", "datetime": "10:45 AM", "status": "In-Consultation", "waiting_time": 12}
    ],
    
    "staff": [
        {"staff_id": "STF-101", "name": "Dr. Farooq Khan", "role": "Emergency CMO", "department": "Emergency", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 98, "assigned_patients": 10, "capacity": 6},
        {"staff_id": "STF-102", "name": "Nurse Anjali Nair", "role": "Triage Nurse", "department": "Emergency", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 96, "assigned_patients": 8, "capacity": 5},
        {"staff_id": "STF-103", "name": "Nurse Rajesh Paul", "role": "Bedside Nurse", "department": "Emergency", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 95, "assigned_patients": 5, "capacity": 4},
        {"staff_id": "STF-104", "name": "Shift B Roster Pool", "role": "Staff Nurses (Evening)", "department": "Emergency", "shift": "Shift B (Evening)", "availability": "Short-Staffed", "workload": 100, "assigned_patients": 2, "capacity": 5},
        
        {"staff_id": "STF-201", "name": "Dr. Anand Sen", "role": "Consultant Cardiologist", "department": "Cardiology", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 45, "assigned_patients": 3, "capacity": 8},
        {"staff_id": "STF-202", "name": "Nurse Kavita M", "role": "Staff Nurse", "department": "Cardiology", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 40, "assigned_patients": 3, "capacity": 6},
        
        {"staff_id": "STF-301", "name": "Dr. Ramesh Mehta", "role": "Sr. Consultant Physician", "department": "General Medicine", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 94, "assigned_patients": 14, "capacity": 8},
        {"staff_id": "STF-302", "name": "Dr. Sunita Rao", "role": "Associate Consultant Physician", "department": "General Medicine", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 32, "assigned_patients": 2, "capacity": 8},
        
        {"staff_id": "STF-401", "name": "Kishore Kumar", "role": "Lab Technician", "department": "Biochemistry Lab", "shift": "Shift A (Morning)", "availability": "Overloaded", "workload": 96, "assigned_patients": 42, "capacity": 25},
        {"staff_id": "STF-402", "name": "Sita Raman", "role": "Discharge Coordinator", "department": "Central Billing/Admin", "shift": "Shift A (Morning)", "availability": "On-Duty", "workload": 88, "assigned_patients": 12, "capacity": 8}
    ],
    
    "diagnostics": [
        {
            "test_id": "TEST-101",
            "test": "Troponin-I STAT",
            "patient_id": "P-101",
            "department": "Emergency",
            "status": "Processing Delayed",
            "requested_time": "08:30 AM",
            "expected_completion": "09:15 AM",
            "delay_minutes": 75,
            "is_stat": True,
            "delay_reason": "Biochemistry Analyzer 2 queue backlog + reagent calibration pause"
        },
        {
            "test_id": "TEST-102",
            "test": "CBC & Blood Culture STAT",
            "patient_id": "P-106",
            "department": "Emergency",
            "status": "Processing Delayed",
            "requested_time": "08:45 AM",
            "expected_completion": "09:30 AM",
            "delay_minutes": 60,
            "is_stat": True,
            "delay_reason": "Sample batching bottleneck in Hematology"
        },
        {
            "test_id": "TEST-103",
            "test": "Arterial Blood Gas (ABG) STAT",
            "patient_id": "P-108",
            "department": "Emergency",
            "status": "Processing Delayed",
            "requested_time": "09:10 AM",
            "expected_completion": "09:40 AM",
            "delay_minutes": 50,
            "is_stat": True,
            "delay_reason": "Lab technician handling multiple urgent trauma draws"
        },
        {
            "test_id": "TEST-104",
            "test": "Ultrasound Abdomen",
            "patient_id": "P-103",
            "department": "Emergency",
            "status": "Awaiting Radiologist",
            "requested_time": "09:00 AM",
            "expected_completion": "09:45 AM",
            "delay_minutes": 45,
            "is_stat": False,
            "delay_reason": "Sonologist called to OT for emergency intraoperative scan"
        },
        {
            "test_id": "TEST-201",
            "test": "2D Echocardiography",
            "patient_id": "P-202",
            "department": "Cardiology",
            "status": "Completed",
            "requested_time": "08:15 AM",
            "expected_completion": "09:00 AM",
            "delay_minutes": 0,
            "is_stat": False,
            "delay_reason": None
        }
    ],
    
    "admissions": [
        {"admission_id": "ADM-01", "patient_id": "P-101", "admission_time": "08:15 AM", "department": "Emergency", "ward": "Emergency", "expected_discharge": "TBD", "bed_id": "ED-01", "status": "Active"},
        {"admission_id": "ADM-02", "patient_id": "P-102", "admission_time": "Yesterday 06:00 PM", "department": "Emergency", "ward": "Emergency", "expected_discharge": "Today 08:00 AM", "bed_id": "ED-02", "status": "Discharge Order Placed"},
        {"admission_id": "ADM-03", "patient_id": "P-103", "admission_time": "08:45 AM", "department": "Emergency", "ward": "Emergency", "expected_discharge": "TBD", "bed_id": "ED-03", "status": "Active"},
        {"admission_id": "ADM-04", "patient_id": "P-104", "admission_time": "09:10 AM", "department": "Emergency", "ward": "Emergency", "expected_discharge": "Today 02:00 PM", "bed_id": "ED-04", "status": "Active"},
        {"admission_id": "ADM-05", "patient_id": "P-105", "admission_time": "Yesterday 08:30 PM", "department": "Emergency", "ward": "Emergency", "expected_discharge": "Today 08:30 AM", "bed_id": "ED-05", "status": "Discharge Order Placed"},
        {"admission_id": "ADM-06", "patient_id": "P-106", "admission_time": "09:00 AM (Pending Bed)", "department": "Emergency", "ward": "Emergency", "expected_discharge": "TBD", "bed_id": None, "status": "Awaiting Bed Assignment"}
    ],
    
    "discharges": [
        {
            "discharge_id": "DIS-01",
            "patient_id": "P-102",
            "bed_id": "ED-02",
            "ward": "Emergency",
            "request_time": "07:45 AM",
            "pending_tasks": [
                "Insurance TPA Final Bill Authorization",
                "Resident Physician Discharge Summary Counter-Signoff"
            ],
            "medication_status": "Ready",
            "document_status": "Awaiting Insurance Approval & Signoff",
            "is_stuck": True,
            "holding_hours": 3.25
        },
        {
            "discharge_id": "DIS-02",
            "patient_id": "P-105",
            "bed_id": "ED-05",
            "ward": "Emergency",
            "request_time": "08:15 AM",
            "pending_tasks": [
                "Hospital Pharmacy Take-Home Inhaler Dispensing",
                "Patient Family Counseling by Duty Nurse"
            ],
            "medication_status": "Pending Pharmacy Dispensing (Queued 2h 45m)",
            "document_status": "Signed & Approved",
            "is_stuck": True,
            "holding_hours": 2.75
        },
        {
            "discharge_id": "DIS-03",
            "patient_id": "P-312",
            "bed_id": "GM-03",
            "ward": "General Medicine Ward 2A",
            "request_time": "08:50 AM",
            "pending_tasks": [
                "Pharmacy Return Reconciliation",
                "Billing Cash Counter Clearance"
            ],
            "medication_status": "Pending Pharmacy Return",
            "document_status": "Pending Billing Reconciliation",
            "is_stuck": True,
            "holding_hours": 2.1
        }
    ],
    
    "feedback": [
        {
            "feedback_id": "FB-01",
            "patient_id": "P-106 (Attendant)",
            "department": "Emergency",
            "complaint": "Father (72 yrs) has been waiting in severe distress on a triage chair for 2 hours and 20 minutes! Staff says no beds are free inside emergency.",
            "category": "Wait Time & Bed Unavailability",
            "severity": "Critical",
            "resolution_status": "Escalated",
            "linked_operational_issue": "ED Bed Gridlock due to 2 Discharges Blocked by Paperwork & 0 Vacant Beds"
        },
        {
            "feedback_id": "FB-02",
            "patient_id": "P-102 (Family)",
            "department": "Emergency",
            "complaint": "Doctor said my mother can go home at 8 AM. We are still occupying this bed at 11 AM because insurance desk hasn't sent the discharge authorization!",
            "category": "Discharge Delay",
            "severity": "High",
            "resolution_status": "Open",
            "linked_operational_issue": "Discharge DIS-01 stuck on Insurance TPA and Resident Signoff"
        },
        {
            "feedback_id": "FB-03",
            "patient_id": "P-301",
            "department": "General Medicine",
            "complaint": "Had a 10:00 AM token for Dr. Ramesh Mehta. Waiting for 1.5 hours in crowded hallway while Dr. Sunita Rao's room next door appears completely empty.",
            "category": "Wait Time",
            "severity": "High",
            "resolution_status": "Open",
            "linked_operational_issue": "OPD Doctor Queue Mismatch: Dr. Mehta 14 queue vs Dr. Rao idle slots"
        },
        {
            "feedback_id": "FB-04",
            "patient_id": "P-101 (Attendant)",
            "department": "Emergency",
            "complaint": "Blood drawn for heart enzyme test over 80 minutes ago. Emergency doctor says they cannot decide ICU transfer without Troponin test result.",
            "category": "Diagnostic Delay",
            "severity": "Critical",
            "resolution_status": "Escalated",
            "linked_operational_issue": "STAT Troponin-I test TEST-101 delayed in Biochemistry analyzer backlog"
        }
    ]
}

def get_fresh_hospital_data() -> Dict[str, Any]:
    """Returns an isolated deep-copy of the baseline hospital data."""
    return deepcopy(INITIAL_HOSPITAL_DATA)
