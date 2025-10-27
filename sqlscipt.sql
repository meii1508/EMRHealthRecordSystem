INSERT INTO emr_patients (
    patient_id,
    medical_id,
    first_name,
    last_name,
    date_of_birth,
    gender,
    address,
    phone_number,
    email
) VALUES
    (
        'P0001',
        'MED100001',
        'Nguyen',
        'Van A',
        '1985-07-23',
        'M',
        '123 Đường Lê Lợi, Quận 1, TP. HCM',
        '0912345678',
        'nguyenvana@example.com'
    ),
    (
        'P0002',
        'MED100002',
        'Tran',
        'Thi B',
        '1990-11-05',
        'F',
        '456 Đường Nguyễn Huệ, Quận 1, TP. HCM',
        '0987654321',
        'tranthib@example.org'
    ),
    (
        'P0003',
        'MED100003',
        'Le',
        'Van C',
        '1978-02-14',
        'M',
        '789 Đường Pasteur, Quận 3, TP. HCM',
        '0901122334',
        'levanc@example.com'
    ),
    (
        'P0004',
        'MED100004',
        'Pham',
        'Thi D',
        '1992-03-30',
        'F',
        '012 Đường Trần Hưng Đạo, Quận 5, TP. HCM',
        '0922233445',
        'phamthid@example.net'
    ),
    (
        'P0005',
        'MED100005',
        'Hoang',
        'Van E',
        '1980-12-10',
        'O',
        '345 Đường Hai Bà Trưng, Quận 3, TP. HCM',
        '0933344556',
        'hoangvane@example.org'
    );
-- INSERT dữ liệu cho bảng emr_visits
INSERT INTO emr_visits (
    visit_id,
    patient_id,
    doctor_id,
    department_id,
    facility_id,
    visit_date,
    symptoms,
    diagnosis,
    notes,
    status
) VALUES
    (
        'V0001',           -- Khóa chính visit_id
        'P0001',           -- Tham chiếu đến bệnh nhân P0001
        'D001',            -- Mã bác sĩ
        'DEP01',           -- Mã phòng ban (khoa)
        'FAC01',           -- Mã cơ sở (facility)
        '2025-05-20 10:00:00', 
        'Fever, cough',    -- Triệu chứng
        'Common cold',     -- Chẩn đoán
        'Prescribed rest and fluids',
        'completed'        -- Trạng thái cuộc khám
    ),
    (
        'V0002',
        'P0002',
        'D002',
        'DEP02',
        'FAC01',
        '2025-05-22 11:00:00',
        'Headache',
        'Migraine',
        'Recommended low-light environment',
        'completed'
    ),
    (
        'V0003',
        'P0003',
        'D003',
        'DEP03',
        'FAC02',
        '2025-05-25 09:30:00',
        'Abdominal pain',
        'Gastritis',
        'Ordered lab tests, patient fasting',
        'in_progress'
    ),
    (
        'V0004',
        'P0004',
        'D004',
        'DEP04',
        'FAC02',
        '2025-05-28 14:00:00',
        'Chest pain',
        'Angina',
        'Monitored vitals, scheduled ECG',
        'completed'
    ),
    (
        'V0005',
        'P0005',
        'D005',
        'DEP05',
        'FAC03',
        '2025-05-30 08:00:00',
        'Fatigue',
        'Anemia',
        'Checked hemoglobin levels',
        'completed'
    );


-- INSERT dữ liệu cho bảng emr_prescriptions
INSERT INTO emr_prescriptions (
    prescription_id,
    visit_id,
    medication_name,
    dosage,
    frequency,
    duration,
    instructions,
    prescribed_by,
    prescribed_date,
    status
) VALUES
    (
        'PR0001',
        'V0001',
        'Paracetamol',
        '500mg',
        'TID',                   -- 3 lần/ngày (Three times a day)
        '5 days',
        'Take after meals',
        'D001',
        '2025-05-20 10:15:00',
        'completed'
    ),
    (
        'PR0002',
        'V0002',
        'Ibuprofen',
        '200mg',
        'BID',                   -- 2 lần/ngày (Twice a day)
        '7 days',
        'Take with water',
        'D002',
        '2025-05-22 11:10:00',
        'completed'
    ),
    (
        'PR0003',
        'V0003',
        'Omeprazole',
        '20mg',
        'QD',                    -- 1 lần/ngày (Once a day)
        '14 days',
        'Take before breakfast',
        'D003',
        '2025-05-25 09:35:00',
        'active'
    ),
    (
        'PR0004',
        'V0004',
        'Aspirin',
        '81mg',
        'QD',
        '30 days',
        'Once daily in the morning',
        'D004',
        '2025-05-28 14:10:00',
        'active'
    ),
    (
        'PR0005',
        'V0005',
        'Ferrous sulfate',
        '325mg',
        'TID',
        '60 days',
        'Take with vitamin C supplement',
        'D005',
        '2025-05-30 08:05:00',
        'active'
    );


-- INSERT dữ liệu cho bảng emr_tests
INSERT INTO emr_tests (
    test_id,
    visit_id,
    test_name,
    test_type,
    ordered_by,
    ordered_date,
    performed_date,
    results,
    status
) VALUES
    (
        'T0001',
        'V0001',
        'CBC',
        'laboratory',
        'D001',
        '2025-05-20 10:05:00',
        '2025-05-20 14:00:00',
        'Normal white blood cell count',
        'completed'
    ),
    (
        'T0002',
        'V0002',
        'MRI Head',
        'imaging',
        'D002',
        '2025-05-22 11:05:00',
        '2025-05-22 16:00:00',
        'No abnormalities detected',
        'completed'
    ),
    (
        'T0003',
        'V0003',
        'Abdominal ultrasound',
        'imaging',
        'D003',
        '2025-05-25 09:32:00',
        NULL,                    -- Chưa thực hiện (pending)
        NULL,
        'ordered'
    ),
    (
        'T0004',
        'V0004',
        'ECG',
        'other',
        'D004',
        '2025-05-28 14:05:00',
        '2025-05-28 14:30:00',
        'ST-segment depression observed',
        'completed'
    ),
    (
        'T0005',
        'V0005',
        'CBC',
        'laboratory',
        'D005',
        '2025-05-30 08:02:00',
        '2025-05-30 12:00:00',
        'Hemoglobin 9.5 g/dL (Low)',
        'completed'
    );
