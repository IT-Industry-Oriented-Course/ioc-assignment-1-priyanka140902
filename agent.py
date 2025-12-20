# agent.py
# Clinical Workflow Orchestration Agent (Deterministic, POC)

from tools import (
    search_patient,
    check_insurance_eligibility,
    find_available_slots,
    book_appointment
)

def run_agent(user_query: str):
    print("User Query:", user_query)

    # 1️⃣ Extract patient name (hardcoded for POC)
    patient_name = "Ravi Kumar"

    # 2️⃣ Search patient
    patient = search_patient.run(patient_name)
    if not patient:
        print("❌ Patient not found")
        return
    print("Patient Found:", patient)

    # 3️⃣ Check insurance eligibility
    insurance = check_insurance_eligibility.run(patient["patient_id"])
    print("Insurance Status:", insurance)

    if not insurance["eligible"]:
        print("❌ Insurance not eligible. Cannot proceed.")
        return

    # 4️⃣ Find available appointment slots
    slots = find_available_slots.run({
        "department": "Cardiology",
        "date": "2025-01-21"
    })
    print("Available Slots:", slots)

    # 5️⃣ Book appointment
    appointment = book_appointment.run({
        "patient_id": patient["patient_id"],
        "department": slots["department"],
        "date": slots["date"],
        "time": "10:00 AM"
    })
    print("Appointment Confirmed:", appointment)

    print("✅ AGENT FLOW COMPLETED")


if __name__ == "__main__":
    run_agent(
        "Schedule a cardiology follow-up for patient Ravi Kumar next week and check insurance eligibility"
    )
