from app.db_connection import get_connection


# 1. Add Doctor and return the generated DoctorID
def add_doctor(first_name, last_name, specialization,
              clinic_id, consultation_fee, years_of_experience):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO Doctor
        (FirstName, LastName, Specialization, ClinicID,
         ConsultationFee, YearsOfExperience)
        OUTPUT INSERTED.DoctorID
        VALUES (?, ?, ?, ?, ?, ?)
        """

        cursor.execute(
            query,
            (first_name, last_name, specialization,
             clinic_id, consultation_fee, years_of_experience)
        )

        doctor_id = cursor.fetchone()[0]
        connection.commit()

        print(f"Doctor added successfully! Doctor ID: {doctor_id}")
        return doctor_id

    except Exception as error:
        print("Error adding doctor:", error)
        connection.rollback()
        return None

    finally:
        connection.close()


# 2. View All Doctors
def get_all_doctors():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM Doctor")
        return cursor.fetchall()

    except Exception as error:
        print("Error fetching doctors:", error)
        return []

    finally:
        connection.close()


# 3. Get Doctor By ID
def get_doctor_by_id(doctor_id):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Doctor WHERE DoctorID = ?",
            (doctor_id,)
        )

        return cursor.fetchone()

    except Exception as error:
        print("Error fetching doctor:", error)
        return None

    finally:
        connection.close()


# 4. Update Doctor
def update_doctor(doctor_id, first_name, last_name,
                  specialization, clinic_id,
                  consultation_fee, years_of_experience):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
        UPDATE Doctor
        SET FirstName = ?,
            LastName = ?,
            Specialization = ?,
            ClinicID = ?,
            ConsultationFee = ?,
            YearsOfExperience = ?
        WHERE DoctorID = ?
        """

        cursor.execute(
            query,
            (first_name, last_name, specialization,
             clinic_id, consultation_fee,
             years_of_experience, doctor_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error updating doctor:", error)
        connection.rollback()
        return False

    finally:
        connection.close()


# 5. Delete Doctor
def delete_doctor(doctor_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Doctor WHERE DoctorID = ?",
            (doctor_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error deleting doctor:", error)
        connection.rollback()
        return False

    finally:
        connection.close()