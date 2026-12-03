USE student_performance;

-- Baseline: inspect query plan before adding the secondary indexes.
EXPLAIN SELECT * FROM student WHERE roll_no='2601940002';
EXPLAIN SELECT s.roll_no,s.student_name
FROM student s JOIN enrollment e ON e.student_id=s.student_id
WHERE s.department_id=1;

-- Add indexes useful for common filtering and joins.
CREATE INDEX idx_student_department ON student(department_id);
CREATE INDEX idx_student_name ON student(student_name);
CREATE INDEX idx_enrollment_student_semester ON enrollment(student_id,semester_id);
CREATE INDEX idx_enrollment_course ON enrollment(course_id);
CREATE INDEX idx_attendance_percentage ON attendance(attendance_percentage);

-- Unique index on roll_no is already created by UNIQUE constraint.
-- Compare plans after indexes.
EXPLAIN SELECT * FROM student WHERE roll_no='2601940002';
EXPLAIN SELECT s.roll_no,s.student_name
FROM student s JOIN enrollment e ON e.student_id=s.student_id
WHERE s.department_id=1;

-- For timing: run each SELECT repeatedly in MySQL Workbench and record execution time.
-- Do not invent performance numbers; capture actual timings on your machine.
