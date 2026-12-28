
from dao.service_interfaces import IAppointmentService
from app import appointment_service as appointment_dao


class AppointmentService(IAppointmentService):

    def get_appointment_by_id(self, appointment_id):
        return appointment_dao.get_appointment_by_id(appointment_id)

    def get_all_appointments(self):
        return appointment_dao.get_all_appointments()

    def add_appointment(self, appointment_data):
        return appointment_dao.add_appointment(
            appointment_data.patient.patient_id,
            appointment_data.doctor.doctor_id,
            appointment_data.appointment_date,
            appointment_data.status,
            appointment_data.reason
        )

    def update_appointment(self, appointment_data):
        return appointment_dao.update_appointment(
            appointment_data.appointment_id,
            appointment_data.patient.patient_id,
            appointment_data.doctor.doctor_id,
            appointment_data.appointment_date,
            appointment_data.status,
            appointment_data.reason
        )

    def delete_appointment(self, appointment_id):
        return appointment_dao.delete_appointment(appointment_id)
