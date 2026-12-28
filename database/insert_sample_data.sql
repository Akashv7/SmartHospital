
USE SmartHospitalDB;
GO

-- 1. INSERT 10 CLINICS

INSERT INTO dbo.Clinic
(ClinicName, City, ContactNumber)
VALUES
('Apollo Clinic', 'Chennai', '9876500001'),
('City Care Hospital', 'Coimbatore', '9876500002'),
('Green Health Clinic', 'Salem', '9876500003'),
('Sunrise Hospital', 'Madurai', '9876500004'),
('Life Care Clinic', 'Trichy', '9876500005'),
('Global Health Center', 'Erode', '9876500006'),
('Metro Hospital', 'Chennai', '9876500007'),
('Royal Care Clinic', 'Tiruppur', '9876500008'),
('Prime Hospital', 'Vellore', '9876500009'),
('Wellness Clinic', 'Chennai', '9876500010');
GO

-- 2. INSERT 10 PATIENTS

INSERT INTO dbo.Patient
(FirstName, LastName, DateOfBirth, Gender, Phone,
 Email, BloodGroup, RegisteredDate)
VALUES
('Arun', 'Kumar', '2000-05-12', 'Male', '9000000001', 'arun@gmail.com', 'O+', '2026-01-01'),
('Priya', 'Sharma', '1998-08-20', 'Female', '9000000002', 'priya@gmail.com', 'A+', '2026-01-02'),
('Rahul', 'Raj', '1995-03-15', 'Male', '9000000003', 'rahul@gmail.com', 'B+', '2026-01-03'),
('Divya', 'Mohan', '2001-11-10', 'Female', '9000000004', 'divya@gmail.com', 'AB+', '2026-01-04'),
('Karthik', 'Raja', '1997-06-25', 'Male', '9000000005', 'karthik@gmail.com', 'O-', '2026-01-05'),
('Sneha', 'Devi', '1999-02-18', 'Female', '9000000006', 'sneha@gmail.com', 'B-', '2026-01-06'),
('Vijay', 'Anand', '1994-09-09', 'Male', '9000000007', 'vijay@gmail.com', 'A-', '2026-01-07'),
('Meena', 'Lakshmi', '2002-12-01', 'Female', '9000000008', 'meena@gmail.com', 'O+', '2026-01-08'),
('Suresh', 'Babu', '1996-04-14', 'Male', '9000000009', 'suresh@gmail.com', 'AB-', '2026-01-09'),
('Anitha', 'Rani', '2000-07-30', 'Female', '9000000010', 'anitha@gmail.com', 'A+', '2026-01-10');
GO

-- 3. INSERT 10 DOCTORS

INSERT INTO dbo.Doctor
(FirstName, LastName, Specialization, ClinicID,
 ConsultationFee, YearsOfExperience)
VALUES
('Ramesh', 'Kumar', 'Cardiology', 1, 800, 15),
('Lakshmi', 'Devi', 'Neurology', 2, 1000, 12),
('Sanjay', 'Raj', 'Orthopedics', 3, 700, 10),
('Meera', 'Sharma', 'Dermatology', 4, 600, 8),
('Prakash', 'Anand', 'Pediatrics', 5, 500, 9),
('Kavitha', 'Rani', 'Gynecology', 6, 750, 11),
('Arun', 'Mohan', 'Cardiology', 7, 900, 14),
('Divya', 'Raja', 'Neurology', 8, 850, 7),
('Suresh', 'Babu', 'Orthopedics', 9, 650, 13),
('Anitha', 'Devi', 'Dermatology', 10, 550, 6);
GO

-- 4. INSERT 200 APPOINTMENTS

DECLARE @i INT = 1;

WHILE @i <= 200
BEGIN
    INSERT INTO dbo.Appointment
    (PatientID, DoctorID, AppointmentDate, Reason)
    VALUES
    (
        ((@i - 1) % 10) + 1,
        ((@i - 1) % 10) + 1,
        DATEADD(DAY, @i - 1, CAST('2026-01-01T10:00:00' AS DATETIME2)),
        'General Consultation'
    );

    SET @i = @i + 1;
END;
GO

-- 5. INSERT 10 PRESCRIPTIONS

INSERT INTO dbo.Prescription
(AppointmentID, MedicineName, Dosage, DurationDays)
VALUES
(1, 'Paracetamol', '500mg', 5),
(2, 'Amoxicillin', '250mg', 7),
(3, 'Cetirizine', '10mg', 3),
(4, 'Vitamin D', '1000IU', 30),
(5, 'Ibuprofen', '200mg', 5),
(6, 'Azithromycin', '500mg', 3),
(7, 'Omeprazole', '20mg', 14),
(8, 'Metformin', '500mg', 30),
(9, 'Calcium', '500mg', 15),
(10, 'ORS', '1 sachet', 2);
GO

-- 6. INSERT 10 BILLING RECORDS

INSERT INTO dbo.Billing
(AppointmentID, Amount, PaymentStatus, BillDate)
VALUES
(1, 800, 'Paid', '2026-01-01'),
(2, 1000, 'Pending', '2026-01-02'),
(3, 700, 'Paid', '2026-01-03'),
(4, 600, 'Paid', '2026-01-04'),
(5, 500, 'Pending', '2026-01-05'),
(6, 750, 'Paid', '2026-01-06'),
(7, 900, 'Paid', '2026-01-07'),
(8, 850, 'Pending', '2026-01-08'),
(9, 650, 'Paid', '2026-01-09'),
(10, 550, 'Paid', '2026-01-10');
GO

-- 7. VERIFY ALL RECORD COUNTS

SELECT 'Clinic' AS TableName, COUNT(*) AS TotalRows FROM dbo.Clinic
UNION ALL
SELECT 'Patient', COUNT(*) FROM dbo.Patient
UNION ALL
SELECT 'Doctor', COUNT(*) FROM dbo.Doctor
UNION ALL
SELECT 'Appointment', COUNT(*) FROM dbo.Appointment
UNION ALL
SELECT 'Prescription', COUNT(*) FROM dbo.Prescription
UNION ALL
SELECT 'Billing', COUNT(*) FROM dbo.Billing;
GO
