from datetime import datetime

from app import appointment_service


print("\n========== APPOINTMENT CRUD TEST ==========")

# Test data
PATIENT_ID = 2
DOCTOR_ID = 2

APPOINTMENT_DATE = datetime(2027, 1, 10, 10, 0)

# CREATE
appointment_id = appointment_service.add_appointment(
    PATIENT_ID,
    DOCTOR_ID,
    APPOINTMENT_DATE,
    "Scheduled",
    "CRUD Testing"
)

print("Appointment CREATE:", appointment_id)

if appointment_id is not None:

    # READ
    appointment = appointment_service.get_appointment_by_id(
        appointment_id
    )
    print("Appointment READ:", appointment)

    # UPDATE
    updated = appointment_service.update_appointment(
        appointment_id,
        PATIENT_ID,
        DOCTOR_ID,
        datetime(2027, 1, 10, 11, 0),
        "Confirmed",
        "Updated CRUD Testing"
    )

    print("Appointment UPDATE:", updated)

    # VERIFY UPDATE
    appointment = appointment_service.get_appointment_by_id(
        appointment_id
    )
    print("Updated Appointment:", appointment)

    # DELETE
    deleted = appointment_service.delete_appointment(
        appointment_id
    )

    print("Appointment DELETE:", deleted)

else:
    print("CREATE failed. Remaining tests skipped.")

print("\n========== APPOINTMENT CRUD TEST COMPLETED ==========")