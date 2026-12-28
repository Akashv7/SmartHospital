
from dao.service_interfaces import IBillingService
from app import billing_service as billing_dao


class BillingService(IBillingService):

    def get_billing_by_id(self, billing_id):
        return billing_dao.get_bill_by_id(billing_id)

    def get_all_billings(self):
        return billing_dao.get_all_bills()

    def add_billing(self, billing_data):
        return billing_dao.add_bill(
            billing_data.appointment.appointment_id,
            billing_data.amount,
            billing_data.payment_status,
            billing_data.bill_date
        )

    def update_billing(self, billing_data):
        return billing_dao.update_bill(
            billing_data.bill_id,
            billing_data.appointment.appointment_id,
            billing_data.amount,
            billing_data.payment_status,
            billing_data.bill_date
        )

    def delete_billing(self, billing_id):
        return billing_dao.delete_bill(billing_id)
