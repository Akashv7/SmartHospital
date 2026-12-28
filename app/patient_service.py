from app.db_connection import get_connection


# 1. Add Patient and return generated PatientID
def add_patient(first_name, last_name, dob, gender,
                phone, email, blood_group):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO Patient
        (FirstName, LastName, DateOfBirth, Gender,
         Phone, Email, BloodGroup)
        OUTPUT INSERTED.PatientID
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        cursor.execute(
            query,
            (first_name, last_name, dob, gender,
             phone, email, blood_group)
        )

        patient_id = cursor.fetchone()[0]
        connection.commit()

        print(f"Patient added successfully! Patient ID: {patient_id}")
        return patient_id

    except Exception as error:
        print("Error adding patient:", error)
        connection.rollback()
        return None

    finally:
        connection.close()


# 2. View All Patients
def get_all_patients():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM Patient")
        return cursor.fetchall()

    except Exception as error:
        print("Error fetching patients:", error)
        return []

    finally:
        connection.close()


# 3. Get Patient By ID
def get_patient_by_id(patient_id):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Patient WHERE PatientID = ?",
            (patient_id,)
        )

        return cursor.fetchone()

    except Exception as error:
        print("Error fetching patient:", error)
        return None

    finally:
        connection.close()


# 4. Update Patient
def update_patient(patient_id, first_name, last_name,
                   dob, gender, phone, email, blood_group):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
        UPDATE Patient
        SET FirstName = ?,
            LastName = ?,
            DateOfBirth = ?,
            Gender = ?,
            Phone = ?,
            Email = ?,
            BloodGroup = ?
        WHERE PatientID = ?
        """

        cursor.execute(
            query,
            (first_name, last_name, dob, gender,
             phone, email, blood_group, patient_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error updating patient:", error)
        connection.rollback()
        return False

    finally:
        connection.close()


# 5. Delete Patient
def delete_patient(patient_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Patient WHERE PatientID = ?",
            (patient_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error deleting patient:", error)
        connection.rollback()
        return False

    finally:
        connection.close()