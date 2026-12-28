
USE SmartHospitalDB;
GO

-- 1. CLINIC TABLE
CREATE TABLE Clinic (
    ClinicID INT IDENTITY(1,1) PRIMARY KEY,
    ClinicName NVARCHAR(100) NOT NULL,
    City NVARCHAR(50),
    ContactNumber NVARCHAR(20),
    Capacity INT NOT NULL DEFAULT 50,

    CONSTRAINT CK_Clinic_Capacity
        CHECK (Capacity > 0)
);
GO

-- 2. PATIENT TABLE
CREATE TABLE Patient (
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

-- 3. DOCTOR TABLE
CREATE TABLE Doctor (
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
        REFERENCES Clinic(ClinicID)
);
GO

-- 4. APPOINTMENT TABLE
CREATE TABLE Appointment (
    AppointmentID INT IDENTITY(1,1) PRIMARY KEY,
    PatientID INT NOT NULL,
    DoctorID INT NOT NULL,
    AppointmentDate DATETIME2 NOT NULL,
    Status NVARCHAR(20) DEFAULT 'Scheduled',
    Reason NVARCHAR(200),

    CONSTRAINT FK_Appointment_Patient
        FOREIGN KEY (PatientID)
        REFERENCES Patient(PatientID),

    CONSTRAINT FK_Appointment_Doctor
        FOREIGN KEY (DoctorID)
        REFERENCES Doctor(DoctorID)
);
GO

-- 5. PRESCRIPTION TABLE
CREATE TABLE Prescription (
    PrescriptionID INT IDENTITY(1,1) PRIMARY KEY,
    AppointmentID INT NOT NULL,
    MedicineName NVARCHAR(100),
    Dosage NVARCHAR(50),
    DurationDays INT
        CHECK (DurationDays > 0),

    CONSTRAINT FK_Prescription_Appointment
        FOREIGN KEY (AppointmentID)
        REFERENCES Appointment(AppointmentID)
);
GO

-- 6. BILLING TABLE
CREATE TABLE Billing (
    BillID INT IDENTITY(1,1) PRIMARY KEY,
    AppointmentID INT NOT NULL,
    Amount DECIMAL(10,2)
        CHECK (Amount >= 0),
    PaymentStatus NVARCHAR(20),
    BillDate DATE DEFAULT GETDATE(),

    CONSTRAINT FK_Billing_Appointment
        FOREIGN KEY (AppointmentID)
        REFERENCES Appointment(AppointmentID)
);
GO

-- 7. VERIFY TABLES
SELECT TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE';
GO

-- 8. VERIFY CLINIC CAPACITY
SELECT
    ClinicID,
    ClinicName,
    Capacity
FROM Clinic;
GO

-- 9. VERIFY DOCTOR-CLINIC FOREIGN KEY
EXEC sp_help 'Doctor';
GO
