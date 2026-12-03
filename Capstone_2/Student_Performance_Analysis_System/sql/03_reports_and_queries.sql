USE student_performance;

-- 1. Student-wise academic performance
SELECT s.roll_no, s.student_name, c.course_name, m.total_marks, m.grade, m.result_status
FROM student s
JOIN enrollment e ON e.student_id=s.student_id
JOIN course c ON c.course_id=e.course_id
LEFT JOIN marks m ON m.enrollment_id=e.enrollment_id
ORDER BY s.roll_no, c.course_name;

-- 2. Department-wise average marks and pass percentage
SELECT d.department_name,
       ROUND(AVG(m.total_marks),2) AS average_marks,
       ROUND(100*SUM(m.result_status='PASS')/COUNT(*),2) AS pass_percentage,
       COUNT(*) AS assessed_enrollments
FROM department d
JOIN student s ON s.department_id=d.department_id
JOIN enrollment e ON e.student_id=s.student_id
JOIN marks m ON m.enrollment_id=e.enrollment_id
GROUP BY d.department_id,d.department_name
ORDER BY average_marks DESC;

-- 3. Attendance below 75 percent
SELECT s.roll_no,s.student_name,c.course_name,a.attendance_percentage
FROM attendance a
JOIN enrollment e ON e.enrollment_id=a.enrollment_id
JOIN student s ON s.student_id=e.student_id
JOIN course c ON c.course_id=e.course_id
WHERE a.attendance_percentage < 75
ORDER BY a.attendance_percentage;

-- 4. Top performers (by average total marks)
SELECT s.roll_no,s.student_name,ROUND(AVG(m.total_marks),2) AS average_marks
FROM student s
JOIN enrollment e ON e.student_id=s.student_id
JOIN marks m ON m.enrollment_id=e.enrollment_id
GROUP BY s.student_id,s.roll_no,s.student_name
ORDER BY average_marks DESC LIMIT 5;

-- 5. Course-wise result summary
SELECT c.course_code,c.course_name,COUNT(*) AS students_assessed,
       ROUND(AVG(m.total_marks),2) AS average_marks,
       SUM(m.result_status='PASS') AS passed,
       SUM(m.result_status='FAIL') AS failed
FROM course c
JOIN enrollment e ON e.course_id=c.course_id
JOIN marks m ON m.enrollment_id=e.enrollment_id
GROUP BY c.course_id,c.course_code,c.course_name;

-- 6. Student transcript by roll number
SET @target_roll='2601940002';
SELECT s.roll_no,s.student_name,se.semester_number,c.course_code,c.course_name,
       m.internal_marks,m.external_marks,m.total_marks,m.grade,m.result_status,
       a.attendance_percentage
FROM student s
JOIN enrollment e ON e.student_id=s.student_id
JOIN semester se ON se.semester_id=e.semester_id
JOIN course c ON c.course_id=e.course_id
LEFT JOIN marks m ON m.enrollment_id=e.enrollment_id
LEFT JOIN attendance a ON a.enrollment_id=e.enrollment_id
WHERE s.roll_no=@target_roll;

-- 7. Students needing attention: failed subject OR attendance under 75%
SELECT DISTINCT s.roll_no,s.student_name
FROM student s
JOIN enrollment e ON e.student_id=s.student_id
LEFT JOIN marks m ON m.enrollment_id=e.enrollment_id
LEFT JOIN attendance a ON a.enrollment_id=e.enrollment_id
WHERE m.result_status='FAIL' OR a.attendance_percentage < 75;
