from pydantic import BaseModel
from datetime import date

class Patient(BaseModel):
    patient_id: str
    name: str

class InsuranceEligibility(BaseModel):
    patient_id: str
    eligible: bool

class AppointmentRequest(BaseModel):
    patient_id: str
    department: str
    date: date

class AppointmentConfirmation(BaseModel):
    appointment_id: str
    patient_id: str
    department: str
    date: date
    status: str
