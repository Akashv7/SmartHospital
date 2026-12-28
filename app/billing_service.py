
from app.db_connection import get_connection


def add_bill(appointment_id, amount, payment_status, bill_date):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO Billing
                (AppointmentID, Amount, PaymentStatus, BillDate)
            VALUES (?, ?, ?, ?)
            """,
            (appointment_id, amount, payment_status, bill_date)
        )

        connection.commit()
        print("Bill added successfully!")
        return True

    except Exception as e:
        print("Error adding bill:", e)
        return False

    finally:
        if connection:
            connection.close()


def get_all_bills():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM Billing")
        return cursor.fetchall()

    except Exception as e:
        print("Error fetching bills:", e)
        return []

    finally:
        if connection:
            connection.close()


def get_bill_by_id(bill_id):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Billing WHERE BillID = ?",
            (bill_id,)
        )

        return cursor.fetchone()

    except Exception as e:
        print("Error fetching bill:", e)
        return None

    finally:
        if connection:
            connection.close()


def update_bill(bill_id, appointment_id, amount, payment_status, bill_date):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE Billing
            SET AppointmentID = ?, Amount = ?,
                PaymentStatus = ?, BillDate = ?
            WHERE BillID = ?
            """,
            (appointment_id, amount, payment_status, bill_date, bill_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as e:
        print("Error updating bill:", e)
        return False

    finally:
        if connection:
            connection.close()


def delete_bill(bill_id):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Billing WHERE BillID = ?",
            (bill_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as e:
        print("Error deleting bill:", e)
        return False

    finally:
        if connection:
            connection.close()
