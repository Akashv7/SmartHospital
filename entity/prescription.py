
from exception.hospital_exceptions import PrescriptionValidationError


class Prescription:
    def __init__(
        self,
        prescription_id=None,
        appointment=None,
        medicine_name="",
        dosage="",
        duration_days=0
    ):
        self._prescription_id = prescription_id
        self.appointment = appointment
        self.medicine_name = medicine_name
        self.dosage = dosage
        self.duration_days = duration_days

    @property
    def prescription_id(self):
        return self._prescription_id

    @prescription_id.setter
    def prescription_id(self, value):
        self._prescription_id = value

    @property
    def appointment(self):
        return self._appointment

    @appointment.setter
    def appointment(self, value):
        if value is None:
            raise PrescriptionValidationError(
                "Prescription must be linked to an appointment."
            )
        self._appointment = value

    @property
    def medicine_name(self):
        return self._medicine_name

    @medicine_name.setter
    def medicine_name(self, value):
        if not value or not value.strip():
            raise PrescriptionValidationError(
                "Medicine name cannot be empty."
            )
        self._medicine_name = value.strip()

    @property
    def dosage(self):
        return self._dosage

    @dosage.setter
    def dosage(self, value):
        if not value or not value.strip():
            raise PrescriptionValidationError(
                "Dosage cannot be empty."
            )
        self._dosage = value.strip()

    @property
    def duration_days(self):
        return self._duration_days

    @duration_days.setter
    def duration_days(self, value):
        if not isinstance(value, int) or value <= 0:
            raise PrescriptionValidationError(
                "Duration must be a positive number of days."
            )
        self._duration_days = value

    def validate_dosage(self):
        return bool(self.dosage.strip())

    def check_interaction(self, prescriptions):
        """Basic duplicate-medicine check within the supplied prescriptions."""
        for prescription in prescriptions:
            if prescription is self:
                continue

            if (
                prescription.appointment.patient.patient_id
                == self.appointment.patient.patient_id
                and prescription.medicine_name.lower()
                == self.medicine_name.lower()
            ):
                return True

        return False
