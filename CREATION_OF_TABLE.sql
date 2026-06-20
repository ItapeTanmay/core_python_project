USE linkcode;

DROP TABLE IF EXISTS certificates, fees_transaction, fees, attendance, followups, students, batches, faculty, course, users;

CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('Admin','Faculty','Receptionist') NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE course (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_code VARCHAR(20) UNIQUE NOT NULL,
    course_name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    duration VARCHAR(50) NOT NULL,
    fees DECIMAL(10,2) NOT NULL,
    level ENUM('Beginner','Intermediate','Advanced') DEFAULT 'Beginner'
);

CREATE TABLE faculty (
    faculty_id INT PRIMARY KEY AUTO_INCREMENT,
    faculty_name VARCHAR(150) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    mobile VARCHAR(15) UNIQUE NOT NULL,
    skill VARCHAR(100),
    joining_date DATE NOT NULL,
    department VARCHAR(100),
    status ENUM('Active','On Leave','Resigned') DEFAULT 'Active'
);

CREATE TABLE batches (
    batch_id INT PRIMARY KEY AUTO_INCREMENT,
    batch_code VARCHAR(30) UNIQUE NOT NULL,
    batch_name VARCHAR(100) NOT NULL,
    timing VARCHAR(100) NOT NULL,
    schedule VARCHAR(255),
    start_date DATE NOT NULL,
    end_date DATE,
    capacity INT DEFAULT 30,
    course_id INT NOT NULL,
    faculty_id INT,
    status ENUM('Active','Completed','Cancelled') DEFAULT 'Active',
    CONSTRAINT fk_batch_course FOREIGN KEY (course_id) REFERENCES course(course_id),
    CONSTRAINT fk_batch_faculty FOREIGN KEY (faculty_id) REFERENCES faculty(faculty_id)
);

CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    student_name VARCHAR(150) NOT NULL,
    mobile VARCHAR(15) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE,
    address TEXT,
    date_of_birth DATE,
    gender ENUM('Male','Female','Other') DEFAULT 'Male',
    guardian_name VARCHAR(150),
    admission_date DATE NOT NULL,
    course_id INT NOT NULL,
    batch_id INT NOT NULL,
    status ENUM('Enrolled','Alumni','Withdrawn') DEFAULT 'Enrolled',
    CONSTRAINT fk_student_course FOREIGN KEY (course_id) REFERENCES course(course_id),
    CONSTRAINT fk_student_batch FOREIGN KEY (batch_id) REFERENCES batches(batch_id)
);

CREATE TABLE attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    batch_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present','Absent','Leave') NOT NULL,
    remarks VARCHAR(255),
    CONSTRAINT fk_attendance_student FOREIGN KEY (student_id) REFERENCES students(student_id),
    CONSTRAINT fk_attendance_batch FOREIGN KEY (batch_id) REFERENCES batches(batch_id)
);

CREATE TABLE followups (
    followup_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    followup_date DATE NOT NULL,
    followup_type ENUM('Phone','Email','Meeting') DEFAULT 'Phone',
    reason VARCHAR(255) NOT NULL,
    next_followup_date DATE,
    remarks TEXT,
    created_by VARCHAR(100),
    CONSTRAINT fk_followup_student FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE fees (
    fees_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    total_fees DECIMAL(10,2) NOT NULL,
    discount_amount DECIMAL(10,2) DEFAULT 0,
    paid_fees DECIMAL(10,2) NOT NULL,
    pending_fees DECIMAL(10,2) NOT NULL,
    due_date DATE,
    status ENUM('Pending','Partially Paid','Paid','Overdue') DEFAULT 'Pending',
    CONSTRAINT fk_fees_student FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE fees_transaction (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    fees_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_date DATE NOT NULL,
    payment_mode ENUM('cash','card','upi','netbanking','cheque') NOT NULL,
    transaction_reference VARCHAR(100),
    remarks VARCHAR(255),
    CONSTRAINT fk_transaction_fees FOREIGN KEY (fees_id) REFERENCES fees(fees_id)
);

CREATE TABLE certificates (
    certificate_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    course_id INT,
    issued_date DATE NOT NULL,
    certificate_no VARCHAR(50) NOT NULL,
    remarks VARCHAR(255),
    CONSTRAINT fk_certificate_student FOREIGN KEY (student_id) REFERENCES students(student_id),
    CONSTRAINT fk_certificate_course FOREIGN KEY (course_id) REFERENCES course(course_id)
);
