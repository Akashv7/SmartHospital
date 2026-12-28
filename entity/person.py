
from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(
        self,
        person_id=None,
        first_name="",
        last_name="",
        phone=""
    ):
        self._person_id = person_id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone

    @property
    def person_id(self):
        return self._person_id

    @person_id.setter
    def person_id(self, value):
        self._person_id = value

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("First name cannot be empty.")
        self._first_name = value.strip()

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Last name cannot be empty.")
        self._last_name = value.strip()

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if not isinstance(value, str) or not value.isdigit():
            raise ValueError("Phone number must contain digits only.")
        if not 10 <= len(value) <= 15:
            raise ValueError("Phone number must contain 10 to 15 digits.")
        self._phone = value

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def validate_contact_info(self):
        return (
            self.first_name.strip() != ""
            and self.last_name.strip() != ""
            and self.phone.isdigit()
            and 10 <= len(self.phone) <= 15
        )

    @abstractmethod
    def get_role(self):
        pass

