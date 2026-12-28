from app.db_connection import get_connection


# 1. Add Clinic and return generated ClinicID
def add_clinic(clinic_name, city, contact_number):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO Clinic
        (ClinicName, City, ContactNumber)
        OUTPUT INSERTED.ClinicID
        VALUES (?, ?, ?)
        """

        cursor.execute(
            query,
            (clinic_name, city, contact_number)
        )

        clinic_id = cursor.fetchone()[0]
        connection.commit()

        print(f"Clinic added successfully! Clinic ID: {clinic_id}")
        return clinic_id

    except Exception as error:
        print("Error adding clinic:", error)
        connection.rollback()
        return None

    finally:
        connection.close()


# 2. View All Clinics
def get_all_clinics():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM Clinic")
        return cursor.fetchall()

    except Exception as error:
        print("Error fetching clinics:", error)
        return []

    finally:
        connection.close()


# 3. Get Clinic By ID
def get_clinic_by_id(clinic_id):

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM Clinic WHERE ClinicID = ?",
            (clinic_id,)
        )

        return cursor.fetchone()

    except Exception as error:
        print("Error fetching clinic:", error)
        return None

    finally:
        connection.close()


# 4. Update Clinic
def update_clinic(clinic_id, clinic_name, city, contact_number):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
        UPDATE Clinic
        SET ClinicName = ?,
            City = ?,
            ContactNumber = ?
        WHERE ClinicID = ?
        """

        cursor.execute(
            query,
            (clinic_name, city, contact_number, clinic_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error updating clinic:", error)
        connection.rollback()
        return False

    finally:
        connection.close()


# 5. Delete Clinic
def delete_clinic(clinic_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM Clinic WHERE ClinicID = ?",
            (clinic_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print("Error deleting clinic:", error)
        connection.rollback()
        return False

    finally:
        connection.close()