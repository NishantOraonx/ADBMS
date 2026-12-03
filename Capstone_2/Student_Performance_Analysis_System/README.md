# Student Performance Analysis System (ADBMS Capstone)

**Student:** Nishant Oraon  
**Roll No.:** 2601940009  
**Technology:** MySQL 8+, MongoDB, Python, Streamlit

## 1. Project scope
A student academic record system to manage departments, semesters, courses, faculty, students, enrollments, marks and attendance. MySQL stores structured transactional data. MongoDB stores flexible student feedback documents.

## 2. Folder contents
- `sql/01_schema.sql` – database and relational tables with keys/constraints
- `sql/02_sample_data.sql` – sample departments, courses, faculty, students, marks and attendance
- `sql/03_reports_and_queries.sql` – required reporting and transcript queries
- `sql/04_indexes_and_benchmark.sql` – EXPLAIN plans and indexes
- `mongodb/feedback_documents.json` – sample feedback documents
- `mongodb/02_setup_and_queries.js` – MongoDB indexes and demo queries
- `app/app.py` – interactive Streamlit dashboard
- `docs/` – report, ER diagram and presentation

## 3. Requirements
- MySQL Server 8.0 or later and MySQL Workbench
- MongoDB Community Server + mongosh (or MongoDB Atlas)
- Python 3.10+

## 4. Setup (Windows)
1. Install and start MySQL Server. Open MySQL Workbench and connect.
2. Open `sql/01_schema.sql` and execute the whole script.
3. Open and execute `sql/02_sample_data.sql`.
4. Execute `sql/03_reports_and_queries.sql` to verify reports.
5. Run `sql/04_indexes_and_benchmark.sql` before/after capturing query plans.
6. Start MongoDB. From the project root, run:
   `mongoimport --uri "mongodb://localhost:27017/" --db student_performance_feedback --collection student_feedback --file mongodb/feedback_documents.json --jsonArray`
7. In a terminal, go to `app` and run:
   `python -m venv .venv`
   ` .venv\Scripts\activate`
   `pip install -r requirements.txt`
8. Set environment variables for MySQL (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) and MongoDB (`MONGO_URI`, `MONGO_DB`). Use the values from `.env.example`; do not put real passwords in submitted files.
9. Run `streamlit run app.py`.

## 5. Index performance demonstration
Run the EXPLAIN statements in `sql/04_indexes_and_benchmark.sql` before and after the index creation. Capture screenshots of the query plan and execution time from your own computer. Actual timings depend on machine, database version and dataset size; do not copy invented performance values into the report.

## 6. Screenshot checklist
Capture your own screenshots of:
1. MySQL schema/tables in Workbench
2. Sample rows in student, enrollment, marks and attendance
3. Department-wise SQL report
4. MongoDB feedback collection and one query result
5. EXPLAIN output before indexes
6. EXPLAIN output after indexes
7. Streamlit dashboard overview
8. Student search/report
9. Attendance view
10. MongoDB feedback tab

## 7. Important
The supplied data is synthetic demonstration data, not real student records. Update it only with authorized data. The dashboard is a prototype for academic demonstration, not a production student information system.
