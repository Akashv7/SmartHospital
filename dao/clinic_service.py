
from dao.service_interfaces import IClinicService
from app import clinic_service as clinic_dao


class ClinicService(IClinicService):

    def get_clinic_by_id(self, clinic_id):
        return clinic_dao.get_clinic_by_id(clinic_id)

    def get_all_clinics(self):
        return clinic_dao.get_all_clinics()

    def add_clinic(self, clinic_data):
        return clinic_dao.add_clinic(
            clinic_data.clinic_name,
            clinic_data.city,
            clinic_data.contact_number
        )

    def update_clinic(self, clinic_data):
        return clinic_dao.update_clinic(
            clinic_data.clinic_id,
            clinic_data.clinic_name,
            clinic_data.city,
            clinic_data.contact_number
        )

    def delete_clinic(self, clinic_id):
        return clinic_dao.delete_clinic(clinic_id)
