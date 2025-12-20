from langchain.tools import tool

@tool
def search_patient(name: str) -> dict:
    """Search patient by name"""
    return {
        "patient_id": "P001",
        "name": name
    }

@tool
def check_insurance_eligibility(patient_id: str) -> dict:
    """Check insurance eligibility"""
    return {
        "patient_id": patient_id,
        "eligible": True
    }

@tool
def find_available_slots(department: str) -> dict:
    """Find available appointment slots"""
    return {
        "department": department,
        "date": "2025-01-21"
    }

@tool
def book_appointment(patient_id: str, department: str, date: str) -> dict:
    """Book appointment"""
    return {
        "appointment_id": "A1001",
        "patient_id": patient_id,
        "department": department,
        "date": date,
        "status": "CONFIRMED"
    }
