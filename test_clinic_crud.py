from app import clinic_service
from dao.clinic_service import ClinicService

clinic_service_layer = ClinicService()

print("\n========== CLINIC CRUD TEST ==========")

# CREATE
clinic_id = clinic_service.add_clinic(
    "Test Medical Center",
    "Coimbatore",
    "9876543210"
)

print("Clinic CREATE:", clinic_id)

if clinic_id is not None:

    # READ
    clinic = clinic_service_layer.get_clinic_by_id(clinic_id)
    print("Clinic READ:", clinic)

    # UPDATE
    updated = clinic_service.update_clinic(
        clinic_id,
        "Updated Medical Center",
        "Chennai",
        "9876543211"
    )
    print("Clinic UPDATE:", updated)

    # VERIFY UPDATE
    clinic = clinic_service_layer.get_clinic_by_id(clinic_id)
    print("Updated Clinic:", clinic)

    # DELETE
    deleted = clinic_service.delete_clinic(clinic_id)
    print("Clinic DELETE:", deleted)

else:
    print("Clinic CRUD test stopped because CREATE failed.")

print("\n========== CLINIC CRUD TEST COMPLETED ==========")