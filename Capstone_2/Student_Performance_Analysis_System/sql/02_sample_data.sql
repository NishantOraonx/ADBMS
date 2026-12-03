USE student_performance;
INSERT INTO department(department_name) VALUES
('Computer Science'),('Management'),('Commerce');

INSERT INTO semester(semester_number,academic_year) VALUES
(1,'2026-2027'),(2,'2026-2027');

INSERT INTO course(course_code,course_name,department_id,credits) VALUES
('CS101','Database Management Systems',1,4),
('CS102','Python Programming',1,4),
('CS103','Computer Networks',1,3),
('MG101','Principles of Management',2,3),
('CM101','Business Accounting',3,3);

INSERT INTO faculty(faculty_name,email,department_id) VALUES
('Asha Sharma','asha.sharma@example.edu',1),
('Rahul Verma','rahul.verma@example.edu',1),
('Meera Singh','meera.singh@example.edu',2),
('Karan Das','karan.das@example.edu',3);

INSERT INTO student(roll_no,student_name,email,gender,admission_year,department_id) VALUES
('2601940001','Aarav Kumar','aarav@example.edu','Male',2026,1),
('2601940002','Diya Sharma','diya@example.edu','Female',2026,1),
('2601940003','Rohan Das','rohan@example.edu','Male',2026,1),
('2601940004','Ananya Singh','ananya@example.edu','Female',2026,2),
('2601940005','Kabir Gupta','kabir@example.edu','Male',2026,2),
('2601940006','Ishita Roy','ishita@example.edu','Female',2026,3),
('2601940007','Vivaan Mehta','vivaan@example.edu','Male',2026,3),
('2601940008','Sara Khan','sara@example.edu','Female',2026,1);

INSERT INTO enrollment(student_id,course_id,semester_id,faculty_id,enrolled_on) VALUES
(1,1,1,1,'2026-08-01'),(2,1,1,1,'2026-08-01'),(3,1,1,1,'2026-08-01'),
(8,1,1,1,'2026-08-01'),(1,2,1,2,'2026-08-01'),(2,2,1,2,'2026-08-01'),
(3,2,1,2,'2026-08-01'),(8,2,1,2,'2026-08-01'),
(4,4,1,3,'2026-08-01'),(5,4,1,3,'2026-08-01'),
(6,5,1,4,'2026-08-01'),(7,5,1,4,'2026-08-01');

INSERT INTO marks(enrollment_id,internal_marks,external_marks,grade,result_status) VALUES
(1,25,58,'A','PASS'),(2,27,62,'A+','PASS'),(3,18,38,'C','PASS'),(4,12,25,'F','FAIL'),
(5,26,60,'A+','PASS'),(6,23,54,'A','PASS'),(7,15,30,'D','FAIL'),(8,28,64,'A+','PASS'),
(9,24,55,'A','PASS'),(10,19,43,'B','PASS'),(11,26,59,'A+','PASS'),(12,20,48,'B','PASS');

INSERT INTO attendance(enrollment_id,classes_held,classes_attended) VALUES
(1,40,36),(2,40,38),(3,40,30),(4,40,25),(5,40,37),(6,40,35),
(7,40,28),(8,40,39),(9,40,34),(10,40,29),(11,40,36),(12,40,32);
