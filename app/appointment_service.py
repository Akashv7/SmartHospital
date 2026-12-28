from app.db_connection import get_connection


# 1. Add Appointment and return generated AppointmentID
def add_appointment(patient_id, doctor_id,
                    appointment_date, status, reason):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        # Check doctor availability
        check_query = """
        SELECT COUNT(*)
        FROM Appointment
        WHERE DoctorID = ?
        AND AppointmentDate = ?
        AND LOWER(Status) <> 'cancelled'
        """

        cursor.execute(check_query, (doctor_id, appointment_date))

        if cursor.fetchone()[0] > 0:
            print("Doctor is already booked!")
            return None

        # Insert appointment
        query = """
        INSERT INTO Appointment
        (PatientID, DoctorID, AppointmentDate, Status, Reason)
        OUTPUT INSERTED.AppointmentID
        VALUES (?, ?, ?, ?, ?)
        """

        cursor.execute(
            query,
            (patient_id, doctor_id, appointment_date, status, reason)
        )

        appointment_id = cursor.fetchone()[0]
        connection.commit()

        print(f"Appointment added successfully! ID: {appointment_id}")
        return appointment_id

    except Exception as error:
        print("Error adding appointment:", error)
        connection.rollback()
        return None

    finally:
        connection.close()


# 2. View All Appointments
def get_all_appointments():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM Appointment")
        return cursor.fetchall()

    except Exception as error:
        print("Error fetching appointments:", error)
        return []

    finally:
        connection.close()


# 3. Get Appointment By ID
def get_appointment_by_id(appointment_id):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Appointment WHERE AppointmentID = ?",
            (appointment_id,)
        )

        return cursor.fetchone()

    except Exception as error:
        print("Error fetching appointment:", error)
        return None

    finally:
        connection.close()


# 4. Update Appointment
def update_appointment(appointment_id, patient_id,
                       doctor_id, appointment_date,
                       status, reason):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        check_query = """
        SELECT COUNT(*)
        FROM Appointment
        WHERE DoctorID = ?
        AND AppointmentDate = ?
        AND AppointmentID <> ?
        AND LOWER(Status) <> 'cancelled'
        """

        cursor.execute(
            check_query,
            (doctor_id, appointment_date, appointment_id)
        )

        if cursor.fetchone()[0] > 0:
            print("Doctor is already booked!")
            return False

        query = """
        UPDATE Appointment
        SET PatientID = ?,
            DoctorID = ?,
            AppointmentDate = ?,
            Status = ?,
            Reason = ?
        WHERE AppointmentID = ?
        """

        cursor.execute(
            query,
            (patient_id, doctor_id, appointment_date,
             status, reason, appointment_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error updating appointment:", error)
        connection.rollback()
        return False

    finally:
        connection.close()


# 5. Delete Appointment
def delete_appointment(appointment_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Appointment WHERE AppointmentID = ?",
            (appointment_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error deleting appointment:", error)
        connection.rollback()
        return False

    finally:
        connection.close()