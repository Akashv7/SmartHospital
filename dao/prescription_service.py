
from dao.service_interfaces import IPrescriptionService
from app import prescription_service as prescription_dao


class PrescriptionService(IPrescriptionService):

    def get_prescription_by_id(self, prescription_id):
        return prescription_dao.get_prescription_by_id(prescription_id)

    def get_all_prescriptions(self):
        return prescription_dao.get_all_prescriptions()

    def add_prescription(self, prescription_data):
        return prescription_dao.add_prescription(
            prescription_data.appointment.appointment_id,
            prescription_data.medicine_name,
            prescription_data.dosage,
            prescription_data.duration_days
        )

    def update_prescription(self, prescription_data):
        return prescription_dao.update_prescription(
            prescription_data.prescription_id,
            prescription_data.appointment.appointment_id,
            prescription_data.medicine_name,
            prescription_data.dosage,
            prescription_data.duration_days
        )

    def delete_prescription(self, prescription_id):
        return prescription_dao.delete_prescription(prescription_id)
