
USE SmartHospitalDB;
GO

-- Check all six table counts
SELECT 'Patient' AS TableName, COUNT(*) AS TotalRows
FROM Patient

UNION ALL

SELECT 'Doctor', COUNT(*) FROM Doctor

UNION ALL

SELECT 'Clinic', COUNT(*) FROM Clinic

UNION ALL

SELECT 'Appointment', COUNT(*) FROM Appointment

UNION ALL

SELECT 'Prescription', COUNT(*) FROM Prescription

UNION ALL

SELECT 'Billing', COUNT(*) FROM Billing;
GO
