
from app.db_connection import get_connection


def add_prescription(appointment_id, medicine_name, dosage, duration_days):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO Prescription
                (AppointmentID, MedicineName, Dosage, DurationDays)
            VALUES (?, ?, ?, ?)
            """,
            (appointment_id, medicine_name, dosage, duration_days)
        )

        connection.commit()
        print("Prescription added successfully!")
        return True

    except Exception as e:
        print("Error adding prescription:", e)
        return False

    finally:
        if connection:
            connection.close()


def get_all_prescriptions():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM Prescription")
        return cursor.fetchall()

    except Exception as e:
        print("Error fetching prescriptions:", e)
        return []

    finally:
        if connection:
            connection.close()


def get_prescription_by_id(prescription_id):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Prescription WHERE PrescriptionID = ?",
            (prescription_id,)
        )

        return cursor.fetchone()

    except Exception as e:
        print("Error fetching prescription:", e)
        return None

    finally:
        if connection:
            connection.close()


def update_prescription(
    prescription_id, appointment_id, medicine_name, dosage, duration_days
):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE Prescription
            SET AppointmentID = ?, MedicineName = ?,
                Dosage = ?, DurationDays = ?
            WHERE PrescriptionID = ?
            """,
            (appointment_id, medicine_name, dosage, duration_days, prescription_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as e:
        print("Error updating prescription:", e)
        return False

    finally:
        if connection:
            connection.close()


def delete_prescription(prescription_id):
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Prescription WHERE PrescriptionID = ?",
            (prescription_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as e:
        print("Error deleting prescription:", e)
        return False

    finally:
        if connection:
            connection.close()
