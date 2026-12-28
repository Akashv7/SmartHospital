
from dao.patient_service import PatientService
from dao.doctor_service import DoctorService

patient_service = PatientService()
doctor_service = DoctorService()

print("\n--- PATIENT SERVICE TEST ---")

patients = patient_service.get_all_patients()
print("Total patients:", len(patients))

patient = patient_service.get_patient_by_id(1)
print("Patient ID 1:", patient)

print("\n--- DOCTOR SERVICE TEST ---")

doctors = doctor_service.get_all_doctors()
print("Total doctors:", len(doctors))

doctor = doctor_service.get_doctor_by_id(1)
print("Doctor ID 1:", doctor)

print("\nService layer tests completed!")
