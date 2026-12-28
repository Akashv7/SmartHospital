
from dao.service_interfaces import IDoctorService
from app import doctor_service as doctor_dao


class DoctorService(IDoctorService):

    def get_doctor_by_id(self, doctor_id):
        doctor = doctor_dao.get_doctor_by_id(doctor_id)

        if doctor is None:
            raise ValueError(
                f"Doctor with ID {doctor_id} not found."
            )

        return doctor

    def get_all_doctors(self):
        return doctor_dao.get_all_doctors()

    def add_doctor(self, doctor_data):
        return doctor_dao.add_doctor(
            doctor_data.first_name,
            doctor_data.last_name,
            doctor_data.specialization,
            doctor_data.clinic_id,
            doctor_data.consultation_fee,
            doctor_data.years_of_experience
        )

    def update_doctor(self, doctor_data):
        return doctor_dao.update_doctor(
            doctor_data.doctor_id,
            doctor_data.first_name,
            doctor_data.last_name,
            doctor_data.specialization,
            doctor_data.clinic_id,
            doctor_data.consultation_fee,
            doctor_data.years_of_experience
        )

    def delete_doctor(self, doctor_id):
        return doctor_dao.delete_doctor(doctor_id)
