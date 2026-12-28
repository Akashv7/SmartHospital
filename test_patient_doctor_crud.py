from app import patient_service, doctor_service


print("\n========== PATIENT CRUD TEST ==========")

# CREATE
patient_id = patient_service.add_patient(
    "Test",
    "Patient",
    "2002-05-15",
    "Male",
    "9888888888",
    "testpatient20261228@gmail.com",
    "O+"
)

print("Patient CREATE:", patient_id)

if patient_id:
    # READ
    patient = patient_service.get_patient_by_id(patient_id)
    print("Patient READ:", patient)

    # UPDATE
    updated = patient_service.update_patient(
        patient_id,
        "Updated",
        "Patient",
        "2002-05-15",
        "Male",
        "9888888888",
        "updatedpatient20261228@gmail.com",
        "O+"
    )
    print("Patient UPDATE:", updated)

    # DELETE
    deleted = patient_service.delete_patient(patient_id)
    print("Patient DELETE:", deleted)


print("\n========== DOCTOR CRUD TEST ==========")

# CREATE
doctor_id = doctor_service.add_doctor(
    "Test",
    "Doctor",
    "General Medicine",
    1,
    500,
    5
)

print("Doctor CREATE:", doctor_id)

if doctor_id:
    # READ
    doctor = doctor_service.get_doctor_by_id(doctor_id)
    print("Doctor READ:", doctor)

    # UPDATE
    updated = doctor_service.update_doctor(
        doctor_id,
        "Updated",
        "Doctor",
        "General Medicine",
        1,
        600,
        6
    )
    print("Doctor UPDATE:", updated)

    # DELETE
    deleted = doctor_service.delete_doctor(doctor_id)
    print("Doctor DELETE:", deleted)


print("\n========== CRUD TEST COMPLETED ==========")
