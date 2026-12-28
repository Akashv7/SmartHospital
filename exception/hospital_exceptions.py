
class InvalidPatientDataError(Exception):
    """Raised when patient details are invalid."""
    pass


class DoctorUnavailableError(Exception):
    """Raised when a doctor is unavailable."""
    pass


class AppointmentConflictError(Exception):
    """Raised when an appointment conflicts with another appointment."""
    pass


class PrescriptionValidationError(Exception):
    """Raised when prescription details are invalid."""
    pass


class BillingError(Exception):
    """Raised when a billing operation fails."""
    pass


class PatientNotFoundError(Exception):
    """Raised when a patient record cannot be found."""
    pass


class ClinicCapacityError(Exception):
    """Raised when clinic capacity is exceeded."""
    pass
