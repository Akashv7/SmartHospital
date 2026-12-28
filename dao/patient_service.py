
from dao.service_interfaces import IPatientService
from app import patient_service as patient_dao
from exception.hospital_exceptions import PatientNotFoundError


class PatientService(IPatientService):

    def get_patient_by_id(self, patient_id):
        patient = patient_dao.get_patient_by_id(patient_id)

        if patient is None:
            raise PatientNotFoundError(
                f"Patient with ID {patient_id} not found."
            )

        return patient

    def get_all_patients(self):
        return patient_dao.get_all_patients()

    def add_patient(self, patient_data):
        return patient_dao.add_patient(
            patient_data.first_name,
            patient_data.last_name,
            patient_data.date_of_birth,
            patient_data.gender,
            patient_data.phone,
            patient_data.email,
            patient_data.blood_group
        )

    def update_patient(self, patient_data):
        return patient_dao.update_patient(
            patient_data.patient_id,
            patient_data.first_name,
            patient_data.last_name,
            patient_data.date_of_birth,
            patient_data.gender,
            patient_data.phone,
            patient_data.email,
            patient_data.blood_group
        )

    def delete_patient(self, patient_id):
        return patient_dao.delete_patient(patient_id)
