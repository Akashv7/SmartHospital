from datetime import date

from entity.person import Person


class Patient(Person):
    def __init__(
        self,
        patient_id=None,
        first_name="",
        last_name="",
        phone="",
        date_of_birth=None,
        gender="",
        blood_group="",
        email="",
        visit_history=None,
        registered_date=None
    ):
        super().__init__(
            person_id=patient_id,
            first_name=first_name,
            last_name=last_name,
            phone=phone
        )

        self.date_of_birth = date_of_birth
        self.gender = gender
        self.blood_group = blood_group
        self.email = email

        self.visit_history = (
            visit_history if visit_history is not None else []
        )
        self.registered_date = registered_date or date.today()

    @property
    def patient_id(self):
        return self._person_id

    @patient_id.setter
    def patient_id(self, value):
        self._person_id = value

    @property
    def date_of_birth(self):
        return self._date_of_birth

    @date_of_birth.setter
    def date_of_birth(self, value):
        if value is not None:
            if not isinstance(value, date):
                raise TypeError("Date of birth must be a date object.")

            if value > date.today():
                raise ValueError("Date of birth cannot be in the future.")

        self._date_of_birth = value

    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        if value:
            allowed = {"Male", "Female", "Other"}

            if value not in allowed:
                raise ValueError("Gender must be Male, Female, or Other.")

        self._gender = value

    @property
    def blood_group(self):
        return self._blood_group

    @blood_group.setter
    def blood_group(self, value):
        if value:
            allowed = {"A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"}

            if value not in allowed:
                raise ValueError("Invalid blood group.")

        self._blood_group = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if value:
            if "@" not in value or "." not in value.split("@")[-1]:
                raise ValueError("Invalid email address.")

            value = value.strip()

        self._email = value

    @property
    def visit_history(self):
        return self._visit_history

    @visit_history.setter
    def visit_history(self, value):
        if not isinstance(value, list):
            raise TypeError("Visit history must be a list.")

        self._visit_history = value

    @property
    def registered_date(self):
        return self._registered_date

    @registered_date.setter
    def registered_date(self, value):
        if not isinstance(value, date):
            raise TypeError("Registered date must be a date object.")

        self._registered_date = value

    def register_patient(self):
        return self.patient_id is not None

    def get_age(self):
        if not isinstance(self.date_of_birth, date):
            raise ValueError("A valid date of birth is required.")

        today = date.today()

        return (
            today.year
            - self.date_of_birth.year
            - (
                (today.month, today.day)
                < (self.date_of_birth.month, self.date_of_birth.day)
            )
        )

    def add_visit(self, appointment):
        if appointment is None:
            raise ValueError("Appointment cannot be empty.")

        self._visit_history.append(appointment)

    def get_role(self):
        return "Patient"