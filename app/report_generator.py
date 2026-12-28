
from app.db_connection import get_connection


def find_most_booked_doctors():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                d.DoctorID,
                d.FirstName,
                d.LastName,
                d.Specialization,
                COUNT(a.AppointmentID) AS TotalAppointments
            FROM Doctor d
            INNER JOIN Appointment a
                ON d.DoctorID = a.DoctorID
            WHERE a.Status <> 'Cancelled'
            GROUP BY
                d.DoctorID,
                d.FirstName,
                d.LastName,
                d.Specialization
            ORDER BY TotalAppointments DESC
        """)

        return cursor.fetchall()

    except Exception as e:
        print("Error generating most booked doctors report:", e)
        return []

    finally:
        if connection:
            connection.close()

def get_monthly_revenue_report():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                YEAR(BillDate) AS RevenueYear,
                MONTH(BillDate) AS RevenueMonth,
                SUM(Amount) AS TotalRevenue
            FROM Billing
            WHERE PaymentStatus = 'Paid'
            GROUP BY YEAR(BillDate), MONTH(BillDate)
            ORDER BY RevenueYear, RevenueMonth
        """)

        return cursor.fetchall()

    except Exception as e:
        print("Error generating monthly revenue report:", e)
        return []

    finally:
        if connection:
            connection.close()

def get_patients_with_no_recent_visit():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                p.PatientID,
                p.FirstName,
                p.LastName,
                p.Phone,
                MAX(a.AppointmentDate) AS LastVisit
            FROM Patient p
            LEFT JOIN Appointment a
                ON p.PatientID = a.PatientID
            GROUP BY
                p.PatientID,
                p.FirstName,
                p.LastName,
                p.Phone
            HAVING
                MAX(a.AppointmentDate) IS NULL
                OR MAX(a.AppointmentDate) < DATEADD(MONTH, -6, GETDATE())
            ORDER BY LastVisit
        """)

        return cursor.fetchall()

    except Exception as e:
        print("Error generating patients report:", e)
        return []

    finally:
        if connection:
            connection.close()

def get_prescription_frequency():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                MedicineName,
                COUNT(*) AS PrescriptionCount
            FROM Prescription
            GROUP BY MedicineName
            ORDER BY PrescriptionCount DESC
        """)

        return cursor.fetchall()

    except Exception as e:
        print("Error generating prescription frequency report:", e)
        return []

    finally:
        if connection:
            connection.close()

def get_average_fee_by_specialization():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                Specialization,
                AVG(ConsultationFee) AS AverageFee
            FROM Doctor
            GROUP BY Specialization
            ORDER BY Specialization
        """)

        return cursor.fetchall()

    except Exception as e:
        print("Error generating average fee report:", e)
        return []

    finally:
        if connection:
            connection.close()

def get_cancelled_appointment_rate():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*) AS TotalAppointments,
                SUM(
                    CASE
                        WHEN Status = 'Cancelled' THEN 1
                        ELSE 0
                    END
                ) AS CancelledAppointments,
                CAST(
                    SUM(
                        CASE
                            WHEN Status = 'Cancelled' THEN 1.0
                            ELSE 0.0
                        END
                    ) * 100.0 / NULLIF(COUNT(*), 0)
                    AS DECIMAL(5,2)
                ) AS CancelledRate
            FROM Appointment
        """)

        return cursor.fetchone()

    except Exception as e:
        print("Error generating cancelled appointment rate:", e)
        return None

    finally:
        if connection:
            connection.close()
