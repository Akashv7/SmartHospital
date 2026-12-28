
USE SmartHospitalDB;
GO

CREATE OR ALTER PROCEDURE sp_BookAppointment
    @PatientID INT,
    @DoctorID INT,
    @AppointmentDate DATETIME2,
    @Reason NVARCHAR(200)
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- Check patient
        IF NOT EXISTS (
            SELECT 1 FROM Patient
            WHERE PatientID = @PatientID
        )
            THROW 50001, 'Patient does not exist', 1;

        -- Check doctor and get clinic
        DECLARE @ClinicID INT;
        DECLARE @Capacity INT;
        DECLARE @AppointmentCount INT;

        SELECT
            @ClinicID = D.ClinicID,
            @Capacity = C.Capacity
        FROM Doctor D
        JOIN Clinic C ON D.ClinicID = C.ClinicID
        WHERE D.DoctorID = @DoctorID;

        IF @ClinicID IS NULL
            THROW 50002, 'Doctor or clinic not found', 1;

        -- Check doctor appointment conflict
        IF EXISTS (
            SELECT 1
            FROM Appointment
            WHERE DoctorID = @DoctorID
              AND AppointmentDate = @AppointmentDate
              AND Status = 'Scheduled'
        )
            THROW 50003, 'Doctor already booked', 1;

        -- Check daily clinic capacity
        SELECT @AppointmentCount = COUNT(*)
        FROM Appointment A
        JOIN Doctor D ON A.DoctorID = D.DoctorID
        WHERE D.ClinicID = @ClinicID
          AND CAST(A.AppointmentDate AS DATE)
              = CAST(@AppointmentDate AS DATE)
          AND A.Status = 'Scheduled';

        IF @AppointmentCount >= @Capacity
            THROW 50004, 'Clinic capacity exceeded', 1;

        -- Book appointment
        INSERT INTO Appointment (
            PatientID,
            DoctorID,
            AppointmentDate,
            Status,
            Reason
        )
        VALUES (
            @PatientID,
            @DoctorID,
            @AppointmentDate,
            'Scheduled',
            @Reason
        );

        COMMIT TRANSACTION;

        SELECT 'Appointment booked successfully' AS Message;

    END TRY
    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH
END;
GO
