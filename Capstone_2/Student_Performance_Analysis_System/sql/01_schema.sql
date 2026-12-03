-- Student Performance Analysis System | MySQL 8+
CREATE DATABASE IF NOT EXISTS student_performance;
USE student_performance;

CREATE TABLE department (
  department_id INT AUTO_INCREMENT PRIMARY KEY,
  department_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE semester (
  semester_id INT AUTO_INCREMENT PRIMARY KEY,
  semester_number TINYINT NOT NULL UNIQUE,
  academic_year VARCHAR(9) NOT NULL
);

CREATE TABLE course (
  course_id INT AUTO_INCREMENT PRIMARY KEY,
  course_code VARCHAR(20) NOT NULL UNIQUE,
  course_name VARCHAR(120) NOT NULL,
  department_id INT NOT NULL,
  credits TINYINT NOT NULL DEFAULT 3,
  CONSTRAINT fk_course_department FOREIGN KEY (department_id)
    REFERENCES department(department_id)
);

CREATE TABLE faculty (
  faculty_id INT AUTO_INCREMENT PRIMARY KEY,
  faculty_name VARCHAR(120) NOT NULL,
  email VARCHAR(120) UNIQUE,
  department_id INT NOT NULL,
  CONSTRAINT fk_faculty_department FOREIGN KEY (department_id)
    REFERENCES department(department_id)
);

CREATE TABLE student (
  student_id INT AUTO_INCREMENT PRIMARY KEY,
  roll_no VARCHAR(20) NOT NULL UNIQUE,
  student_name VARCHAR(120) NOT NULL,
  email VARCHAR(120) UNIQUE,
  gender VARCHAR(20),
  admission_year YEAR NOT NULL,
  department_id INT NOT NULL,
  CONSTRAINT fk_student_department FOREIGN KEY (department_id)
    REFERENCES department(department_id)
);

CREATE TABLE enrollment (
  enrollment_id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  course_id INT NOT NULL,
  semester_id INT NOT NULL,
  faculty_id INT NOT NULL,
  enrolled_on DATE NOT NULL,
  UNIQUE KEY uq_enrollment (student_id, course_id, semester_id),
  FOREIGN KEY (student_id) REFERENCES student(student_id),
  FOREIGN KEY (course_id) REFERENCES course(course_id),
  FOREIGN KEY (semester_id) REFERENCES semester(semester_id),
  FOREIGN KEY (faculty_id) REFERENCES faculty(faculty_id)
);

CREATE TABLE marks (
  marks_id INT AUTO_INCREMENT PRIMARY KEY,
  enrollment_id INT NOT NULL UNIQUE,
  internal_marks DECIMAL(5,2) NOT NULL,
  external_marks DECIMAL(5,2) NOT NULL,
  total_marks DECIMAL(5,2) GENERATED ALWAYS AS (internal_marks + external_marks) STORED,
  grade VARCHAR(2),
  result_status ENUM('PASS','FAIL') NOT NULL,
  FOREIGN KEY (enrollment_id) REFERENCES enrollment(enrollment_id),
  CHECK (internal_marks BETWEEN 0 AND 30),
  CHECK (external_marks BETWEEN 0 AND 70)
);

CREATE TABLE attendance (
  attendance_id INT AUTO_INCREMENT PRIMARY KEY,
  enrollment_id INT NOT NULL,
  classes_held INT NOT NULL,
  classes_attended INT NOT NULL,
  attendance_percentage DECIMAL(5,2) GENERATED ALWAYS AS
    (CASE WHEN classes_held = 0 THEN 0 ELSE classes_attended * 100.0 / classes_held END) STORED,
  FOREIGN KEY (enrollment_id) REFERENCES enrollment(enrollment_id),
  UNIQUE KEY uq_attendance_enrollment (enrollment_id),
  CHECK (classes_held >= 0),
  CHECK (classes_attended >= 0 AND classes_attended <= classes_held)
);

-- MongoDB stores student feedback documents; relational student_id is retained as a reference.
