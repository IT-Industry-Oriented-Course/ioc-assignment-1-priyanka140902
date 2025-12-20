from fastapi import FastAPI

app = FastAPI()

@app.get("/search_patient")
def search_patient(name: str):
    return {
        "patient_id": "P001",
        "name": name
    }

@app.get("/check_insurance")
def check_insurance(patient_id: str):
    return {
        "patient_id": patient_id,
        "eligible": True
    }

@app.get("/find_slots")
def find_slots(department: str):
    return {
        "department": department,
        "date": "2025-01-21"
    }

@app.post("/book_appointment")
def book_appointment(data: dict):
    return {
        "appointment_id": "A1001",
        "status": "CONFIRMED",
        **data
    }
