
from app.db_connection import get_connection


def main():
    connection = get_connection()

    if connection:
        print("SmartHospital application started!")

        connection.close()
        print("Database connection closed.")


if __name__ == "__main__":
    main()


from app.patient_service import get_patient_by_id

print("\n--- Patient Search Test ---")

patient = get_patient_by_id(1)

if patient:
    print("Patient found!")
    print(patient)
else:
    print("Patient not found!")
