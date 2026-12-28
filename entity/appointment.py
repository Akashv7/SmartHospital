
from datetime import datetime

from exception.hospital_exceptions import (
    AppointmentConflictError,
    DoctorUnavailableError
)


class Appointment:
    VALID_STATUSES = {
        "Scheduled",
        "Confirmed",
        "Completed",
        "Cancelled"
    }

    def __init__(
        self,
        appointment_id=None,
        patient=None,
        doctor=None,
        appointment_date=None,
        status="Scheduled",
        reason=""
    ):
        self._appointment_id = appointment_id
        self._patient = patient
        self._doctor = doctor
        self.appointment_date = appointment_date
        self.status = status
        self.reason = reason

        if patient is None:
            raise ValueError("Patient is required.")

        if doctor is None:
            raise ValueError("Doctor is required.")

        if not isinstance(appointment_date, datetime):
            raise TypeError("Appointment date must be a datetime object.")

        if appointment_date < datetime.now():
            raise ValueError("Appointment cannot be scheduled in the past.")

    @property
    def appointment_id(self):
        return self._appointment_id

    @appointment_id.setter
    def appointment_id(self, value):
        self._appointment_id = value

    @property
    def patient(self):
        return self._patient

    @property
    def doctor(self):
        return self._doctor

    @property
    def appointment_date(self):
        return self._appointment_date

    @appointment_date.setter
    def appointment_date(self, value):
        if not isinstance(value, datetime):
            raise TypeError("Appointment date must be a datetime object.")
        if value < datetime.now():
            raise ValueError("Appointment cannot be scheduled in the past.")
        self._appointment_date = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError("Invalid appointment status.")
        self._status = value

    @property
    def reason(self):
        return self._reason

    @reason.setter
    def reason(self, value):
        self._reason = value.strip() if value else ""

    def confirm(self):
        if self.status == "Cancelled":
            raise ValueError("Cancelled appointment cannot be confirmed.")
        self.status = "Confirmed"

    def cancel(self):
        if self.status == "Completed":
            raise ValueError("Completed appointment cannot be cancelled.")
        self.status = "Cancelled"

    def reschedule(self, new_date):
        self.appointment_date = new_date

    def check_conflict(self):
        """Check doctor and patient schedules for an exact time conflict."""
        for existing in self.doctor.schedule:
            if (
                existing is not self
                and existing.appointment_date == self.appointment_date
                and existing.status != "Cancelled"
            ):
                raise DoctorUnavailableError(
                    "Doctor already has an appointment at this time."
                )

        for existing in self.patient.visit_history:
            if (
                existing is not self
                and existing.appointment_date == self.appointment_date
                and existing.status != "Cancelled"
            ):
                raise AppointmentConflictError(
                    "Patient already has an appointment at this time."
                )

        return True
