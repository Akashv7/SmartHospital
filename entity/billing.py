
from datetime import date
from decimal import Decimal, InvalidOperation

from exception.hospital_exceptions import BillingError


class Billing:
    VALID_PAYMENT_STATUSES = {
        "Pending",
        "Paid",
        "Failed",
        "Refunded"
    }

    def __init__(
        self,
        bill_id=None,
        appointment=None,
        amount=0,
        payment_status="Pending",
        bill_date=None
    ):
        self._bill_id = bill_id
        self.appointment = appointment
        self.amount = amount
        self.payment_status = payment_status
        self.bill_date = bill_date or date.today()

    @property
    def bill_id(self):
        return self._bill_id

    @bill_id.setter
    def bill_id(self, value):
        self._bill_id = value

    @property
    def appointment(self):
        return self._appointment

    @appointment.setter
    def appointment(self, value):
        if value is None:
            raise BillingError("Billing must be linked to an appointment.")
        self._appointment = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        try:
            amount = Decimal(str(value))
        except (InvalidOperation, ValueError):
            raise BillingError("Invalid billing amount.")

        if not amount.is_finite() or amount < Decimal("0"):
            raise BillingError("Billing amount cannot be negative.")

        self._amount = amount.quantize(Decimal("0.01"))

    @property
    def payment_status(self):
        return self._payment_status

    @payment_status.setter
    def payment_status(self, value):
        if value not in self.VALID_PAYMENT_STATUSES:
            raise BillingError("Invalid payment status.")
        self._payment_status = value

    @property
    def bill_date(self):
        return self._bill_date

    @bill_date.setter
    def bill_date(self, value):
        if not isinstance(value, date):
            raise BillingError("Bill date must be a date object.")
        self._bill_date = value

    def mark_as_paid(self):
        if self.payment_status == "Refunded":
            raise BillingError("A refunded bill cannot be marked as paid.")
        self.payment_status = "Paid"

    def calculate_total(self, additional_charges=0):
        try:
            additional = Decimal(str(additional_charges))
        except (InvalidOperation, ValueError):
            raise BillingError("Invalid additional charge.")

        if not additional.is_finite() or additional < Decimal("0"):
            raise BillingError("Additional charges cannot be negative.")

        return (self.amount + additional).quantize(Decimal("0.01"))
