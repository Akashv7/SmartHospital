USE SmartHospitalDB;
GO

-- CTE: Count appointments for each doctor

WITH DoctorAppointmentCount AS
(
    SELECT
        DoctorID,
        COUNT(*) AS TotalAppointments
    FROM Appointment
    GROUP BY DoctorID
)
SELECT
    DoctorID,
    TotalAppointments
FROM DoctorAppointmentCount
WHERE TotalAppointments > 10;
GO