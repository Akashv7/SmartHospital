
USE SmartHospitalDB;
GO

-- TEST 1: PRIMARY KEY

SET IDENTITY_INSERT Patient ON;

INSERT INTO Patient
(PatientID, FirstName, LastName, DateOfBirth, Email)
VALUES
(1, 'Test', 'Patient', '2000-01-01', 'test@example.com');

SET IDENTITY_INSERT Patient OFF;
GO



-- TEST 2: UNIQUE CONSTRAINT

INSERT INTO Patient
(FirstName, LastName, DateOfBirth, Email)
VALUES
('Test', 'User', '2000-01-01', 'arun@gmail.com');
GO



-- TEST 3: FOREIGN KEY

INSERT INTO Appointment
(PatientID, DoctorID, AppointmentDate, Reason)
VALUES
(9999, 1, '2026-12-25 10:00:00', 'Test Appointment');
GO



-- TEST 4: CHECK CONSTRAINT

INSERT INTO Billing
(AppointmentID, Amount, PaymentStatus, BillDate)
VALUES
(1, -500, 'Paid', '2026-12-23');
GO



-- TEST 4: CHECK CONSTRAINT

INSERT INTO Billing
(AppointmentID, Amount, PaymentStatus, BillDate)
VALUES
(1, -500, 'Paid', '2026-12-23');
GO


Status NVARCHAR(20) DEFAULT 'Scheduled'



-- TEST 5: DEFAULT CONSTRAINT

BEGIN TRANSACTION;

INSERT INTO Appointment
(PatientID, DoctorID, AppointmentDate, Reason)
VALUES
(1, 1, '2026-12-25 11:00:00', 'Default Status Test');

SELECT TOP 1
    AppointmentID,
    Status
FROM Appointment
ORDER BY AppointmentID DESC;

ROLLBACK TRANSACTION;
GO
