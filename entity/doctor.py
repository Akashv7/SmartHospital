from datetime import datetime, timedelta

from entity.person import Person


class Doctor(Person):
    def __init__(
        self,
        doctor_id=None,
        first_name="",
        last_name="",
        phone="",
        specialization="",
        consultation_fee=0,
        years_of_experience=0,
        schedule=None,
        clinic_id=None
    ):
        super().__init__(
            person_id=doctor_id,
            first_name=first_name,
            last_name=last_name,
            phone=phone
        )

        self.specialization = specialization
        self.consultation_fee = consultation_fee
        self.years_of_experience = years_of_experience
        self.schedule = schedule if schedule is not None else []
        self.clinic_id = clinic_id

    @property
    def doctor_id(self):
        return self._person_id

    @doctor_id.setter
    def doctor_id(self, value):
        self._person_id = value

    @property
    def specialization(self):
        return self._specialization

    @specialization.setter
    def specialization(self, value):
        if not value or not value.strip():
            raise ValueError("Specialization cannot be empty.")

        self._specialization = value.strip()

    @property
    def consultation_fee(self):
        return self._consultation_fee

    @consultation_fee.setter
    def consultation_fee(self, value):
        fee = float(value)

        if fee < 0:
            raise ValueError("Consultation fee cannot be negative.")

        self._consultation_fee = fee

    @property
    def years_of_experience(self):
        return self._years_of_experience

    @years_of_experience.setter
    def years_of_experience(self, value):
        experience = int(value)

        if experience < 0:
            raise ValueError("Experience cannot be negative.")

        self._years_of_experience = experience

    @property
    def schedule(self):
        return self._schedule

    @schedule.setter
    def schedule(self, value):
        if not isinstance(value, list):
            raise TypeError("Schedule must be a list.")

        self._schedule = value

    @property
    def clinic_id(self):
        return self._clinic_id

    @clinic_id.setter
    def clinic_id(self, value):
        self._clinic_id = value

    def is_available(self, slot):
        """Check whether the doctor is available at the requested time."""

        for appointment in self._schedule:
            existing_date = appointment.appointment_date

            if existing_date == slot:
                if appointment.status.lower() != "cancelled":
                    return False

        return True

    def add_to_schedule(self, appointment):
        """Add an appointment if the doctor is available."""

        if not self.is_available(appointment.appointment_date):
            raise ValueError("Doctor is not available for this time slot.")

        self._schedule.append(appointment)

    def calculate_weekly_load(self):
        """Count active appointments scheduled in the next seven days."""

        now = datetime.now()
        week_end = now + timedelta(days=7)

        return sum(
            1
            for appointment in self._schedule
            if now <= appointment.appointment_date <= week_end
            and appointment.status.lower() != "cancelled"
        )

    def get_role(self):
        return "Doctor"