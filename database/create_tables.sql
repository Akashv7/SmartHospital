
USE SmartHospitalDB;
GO

-- 1. CREATE CLINIC TABLE
CREATE TABLE dbo.Clinic (
    ClinicID INT IDENTITY(1,1) PRIMARY KEY,
    ClinicName NVARCHAR(100) NOT NULL,
    City NVARCHAR(50),
    ContactNumber NVARCHAR(20),
    Capacity INT NOT NULL DEFAULT 50,
    CONSTRAINT CK_Clinic_Capacity CHECK (Capacity > 0)
);
GO

-- 2. CREATE PATIENT TABLE
CREATE TABLE dbo.Patient (
    PatientID INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    DateOfBirth DATE NOT NULL,
    Gender NVARCHAR(10),
    Phone NVARCHAR(20),
    Email NVARCHAR(100) UNIQUE,
    BloodGroup NVARCHAR(5),
    RegisteredDate DATE DEFAULT GETDATE()
);
GO

-- 3. CREATE DOCTOR TABLE
CREATE TABLE dbo.Doctor (
    DoctorID INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    Specialization NVARCHAR(80),
    ClinicID INT,
    ConsultationFee DECIMAL(10,2)
        CHECK (ConsultationFee >= 0),
    YearsOfExperience INT,
    CONSTRAINT FK_Doctor_Clinic
        FOREIGN KEY (ClinicID)
        REFERENCES dbo.Clinic(ClinicID)
);
GO

-- 4. CREATE APPOINTMENT TABLE
CREATE TABLE dbo.Appointment (
    AppointmentID INT IDENTITY(1,1) PRIMARY KEY,
    PatientID INT NOT NULL,
    DoctorID INT NOT NULL,
    AppointmentDate DATETIME2 NOT NULL,
    Status NVARCHAR(20) DEFAULT 'Scheduled',
    Reason NVARCHAR(200),
    CONSTRAINT FK_Appointment_Patient
        FOREIGN KEY (PatientID)
        REFERENCES dbo.Patient(PatientID),
    CONSTRAINT FK_Appointment_Doctor
        FOREIGN KEY (DoctorID)
        REFERENCES dbo.Doctor(DoctorID)
);
GO

-- 5. CREATE PRESCRIPTION TABLE
CREATE TABLE dbo.Prescription (
    PrescriptionID INT IDENTITY(1,1) PRIMARY KEY,
    AppointmentID INT NOT NULL,
    MedicineName NVARCHAR(100),
    Dosage NVARCHAR(50),
    DurationDays INT CHECK (DurationDays > 0),
    CONSTRAINT FK_Prescription_Appointment
        FOREIGN KEY (AppointmentID)
        REFERENCES dbo.Appointment(AppointmentID)
);
GO

-- 6. CREATE BILLING TABLE
CREATE TABLE dbo.Billing (
    BillID INT IDENTITY(1,1) PRIMARY KEY,
    AppointmentID INT NOT NULL,
    Amount DECIMAL(10,2) CHECK (Amount >= 0),
    PaymentStatus NVARCHAR(20),
    BillDate DATE DEFAULT GETDATE(),
    CONSTRAINT FK_Billing_Appointment
        FOREIGN KEY (AppointmentID)
        REFERENCES dbo.Appointment(AppointmentID)
);
GO

-- 7. VERIFY CREATED TABLES
SELECT TABLE_SCHEMA, TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_SCHEMA = 'dbo'
  AND TABLE_TYPE = 'BASE TABLE';
GO

-- 8. VERIFY CLINIC TABLE
SELECT ClinicID, ClinicName, Capacity
FROM dbo.Clinic;
GO

-- 9. VERIFY DOCTOR FOREIGN KEY
EXEC sp_help 'dbo.Doctor';
GO
