
USE SmartHospitalDB;
GO

-- 1. Appointment Details View
CREATE OR ALTER VIEW vw_AppointmentDetails
AS
SELECT
    A.AppointmentID,
    P.FirstName + ' ' + P.LastName AS PatientName,
    D.FirstName + ' ' + D.LastName AS DoctorName,
    D.Specialization,
    C.ClinicName,
    A.AppointmentDate,
    A.Status,
    A.Reason
FROM Appointment A
INNER JOIN Patient P
    ON A.PatientID = P.PatientID
INNER JOIN Doctor D
    ON A.DoctorID = D.DoctorID
LEFT JOIN Clinic C
    ON D.ClinicID = C.ClinicID;
GO

-- 2. Monthly Revenue View
CREATE OR ALTER VIEW vw_MonthlyRevenue
AS
SELECT
    YEAR(BillDate) AS RevenueYear,
    MONTH(BillDate) AS RevenueMonth,
    SUM(Amount) AS TotalRevenue
FROM Billing
WHERE PaymentStatus = 'Paid'
GROUP BY
    YEAR(BillDate),
    MONTH(BillDate);
GO

-- 3. Doctor Appointment Summary View
CREATE OR ALTER VIEW vw_DoctorAppointmentSummary
AS
SELECT
    D.DoctorID,
    D.FirstName + ' ' + D.LastName AS DoctorName,
    COUNT(A.AppointmentID) AS TotalAppointments
FROM Doctor D
LEFT JOIN Appointment A
    ON D.DoctorID = A.DoctorID
GROUP BY
    D.DoctorID,
    D.FirstName,
    D.LastName;
GO
