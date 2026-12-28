
from abc import ABC, abstractmethod


class IPatientService(ABC):

    @abstractmethod
    def get_patient_by_id(self, patient_id):
        pass

    @abstractmethod
    def get_all_patients(self):
        pass

    @abstractmethod
    def add_patient(self, patient_data):
        pass

    @abstractmethod
    def update_patient(self, patient_data):
        pass

    @abstractmethod
    def delete_patient(self, patient_id):
        pass


class IDoctorService(ABC):

    @abstractmethod
    def get_doctor_by_id(self, doctor_id):
        pass

    @abstractmethod
    def get_all_doctors(self):
        pass

    @abstractmethod
    def add_doctor(self, doctor_data):
        pass

    @abstractmethod
    def update_doctor(self, doctor_data):
        pass

    @abstractmethod
    def delete_doctor(self, doctor_id):
        pass


class IClinicService(ABC):

    @abstractmethod
    def get_clinic_by_id(self, clinic_id):
        pass

    @abstractmethod
    def get_all_clinics(self):
        pass

    @abstractmethod
    def add_clinic(self, clinic_data):
        pass

    @abstractmethod
    def update_clinic(self, clinic_data):
        pass

    @abstractmethod
    def delete_clinic(self, clinic_id):
        pass


class IAppointmentService(ABC):

    @abstractmethod
    def get_appointment_by_id(self, appointment_id):
        pass

    @abstractmethod
    def get_all_appointments(self):
        pass

    @abstractmethod
    def add_appointment(self, appointment_data):
        pass

    @abstractmethod
    def update_appointment(self, appointment_data):
        pass

    @abstractmethod
    def delete_appointment(self, appointment_id):
        pass


class IPrescriptionService(ABC):

    @abstractmethod
    def get_prescription_by_id(self, prescription_id):
        pass

    @abstractmethod
    def get_all_prescriptions(self):
        pass

    @abstractmethod
    def add_prescription(self, prescription_data):
        pass

    @abstractmethod
    def update_prescription(self, prescription_data):
        pass

    @abstractmethod
    def delete_prescription(self, prescription_id):
        pass


class IBillingService(ABC):

    @abstractmethod
    def get_billing_by_id(self, billing_id):
        pass

    @abstractmethod
    def get_all_billings(self):
        pass

    @abstractmethod
    def add_billing(self, billing_data):
        pass

    @abstractmethod
    def update_billing(self, billing_data):
        pass

    @abstractmethod
    def delete_billing(self, billing_id):
        pass
