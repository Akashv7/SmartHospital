
class Clinic:
    def __init__(
        self,
        clinic_id=None,
        clinic_name="",
        city="",
        contact_number="",
        doctors=None
    ):
        self._clinic_id = clinic_id
        self.clinic_name = clinic_name
        self.city = city
        self.contact_number = contact_number
        self._doctors = doctors if doctors is not None else []

    @property
    def clinic_id(self):
        return self._clinic_id

    @clinic_id.setter
    def clinic_id(self, value):
        self._clinic_id = value

    @property
    def clinic_name(self):
        return self._clinic_name

    @clinic_name.setter
    def clinic_name(self, value):
        if not value or not value.strip():
            raise ValueError("Clinic name cannot be empty.")
        self._clinic_name = value.strip()

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        if not value or not value.strip():
            raise ValueError("City cannot be empty.")
        self._city = value.strip()

    @property
    def contact_number(self):
        return self._contact_number

    @contact_number.setter
    def contact_number(self, value):
        if not value or not value.isdigit():
            raise ValueError("Contact number must contain digits only.")
        if not 10 <= len(value) <= 15:
            raise ValueError("Contact number must contain 10 to 15 digits.")
        self._contact_number = value

    @property
    def doctors(self):
        return self._doctors

    def add_doctor(self, doctor):
        if doctor is None:
            raise ValueError("Doctor cannot be empty.")

        if doctor in self._doctors:
            raise ValueError("Doctor is already assigned to this clinic.")

        doctor.clinic_id = self.clinic_id
        self._doctors.append(doctor)

    def find_doctors_by_specialization(self, specialization):
        return [
            doctor
            for doctor in self._doctors
            if doctor.specialization.lower() == specialization.lower()
        ]

    def can_accept_appointments(self, capacity=50):
        active_appointments = sum(
            1
            for doctor in self._doctors
            for appointment in doctor.schedule
            if appointment.status.lower() != "cancelled"
        )
        return active_appointments < capacity

