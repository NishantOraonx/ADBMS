import os
import pandas as pd
import streamlit as st
import mysql.connector
from pymongo import MongoClient

st.set_page_config(page_title="Student Performance Analysis", page_icon="🎓", layout="wide")
st.title("🎓 Student Performance Analysis System")
st.caption("ADBMS Capstone | MySQL relational database + MongoDB feedback")

def get_mysql():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "student_performance")
    )

def read_sql(query, params=None):
    conn = get_mysql()
    try:
        return pd.read_sql(query, conn, params=params)
    finally:
        conn.close()

try:
    overview = read_sql("""
      SELECT COUNT(DISTINCT s.student_id) AS students,
             COUNT(DISTINCT e.enrollment_id) AS enrollments,
             ROUND(AVG(m.total_marks),2) AS avg_marks,
             ROUND(AVG(a.attendance_percentage),2) AS avg_attendance
      FROM student s
      LEFT JOIN enrollment e ON e.student_id=s.student_id
      LEFT JOIN marks m ON m.enrollment_id=e.enrollment_id
      LEFT JOIN attendance a ON a.enrollment_id=e.enrollment_id
    """)
    k1,k2,k3,k4=st.columns(4)
    k1.metric("Students", int(overview.iloc[0]["students"] or 0))
    k2.metric("Enrollments", int(overview.iloc[0]["enrollments"] or 0))
    k3.metric("Average marks", overview.iloc[0]["avg_marks"])
    k4.metric("Average attendance", f'{overview.iloc[0]["avg_attendance"]}%')

    tab1,tab2,tab3,tab4=st.tabs(["Performance overview","Student records","Attendance","Feedback (MongoDB)"])
    with tab1:
        dept=read_sql("""
          SELECT d.department_name,
                 ROUND(AVG(m.total_marks),2) average_marks,
                 ROUND(100*SUM(m.result_status='PASS')/COUNT(*),2) pass_percentage
          FROM department d JOIN student s ON s.department_id=d.department_id
          JOIN enrollment e ON e.student_id=s.student_id
          JOIN marks m ON m.enrollment_id=e.enrollment_id
          GROUP BY d.department_id,d.department_name
        """)
        st.subheader("Department-wise performance")
        st.dataframe(dept, use_container_width=True, hide_index=True)
        if not dept.empty:
            st.bar_chart(dept.set_index("department_name")["average_marks"])
        top=read_sql("""
          SELECT s.roll_no,s.student_name,ROUND(AVG(m.total_marks),2) average_marks
          FROM student s JOIN enrollment e ON e.student_id=s.student_id
          JOIN marks m ON m.enrollment_id=e.enrollment_id
          GROUP BY s.student_id,s.roll_no,s.student_name
          ORDER BY average_marks DESC LIMIT 5
        """)
        st.subheader("Top performers")
        st.dataframe(top,use_container_width=True,hide_index=True)
    with tab2:
        records=read_sql("""
          SELECT s.roll_no,s.student_name,d.department_name,c.course_name,
                 m.total_marks,m.grade,m.result_status
          FROM student s JOIN department d ON d.department_id=s.department_id
          JOIN enrollment e ON e.student_id=s.student_id
          JOIN course c ON c.course_id=e.course_id
          LEFT JOIN marks m ON m.enrollment_id=e.enrollment_id
          ORDER BY s.roll_no
        """)
        search=st.text_input("Search by roll number or student name")
        if search:
            records=records[records.apply(lambda r: search.lower() in " ".join(map(str,r.values)).lower(),axis=1)]
        st.dataframe(records,use_container_width=True,hide_index=True)
        st.download_button("Download student report CSV",records.to_csv(index=False).encode(), "student_performance_report.csv","text/csv")
    with tab3:
        att=read_sql("""
          SELECT s.roll_no,s.student_name,c.course_name,a.classes_held,
                 a.classes_attended,a.attendance_percentage
          FROM attendance a JOIN enrollment e ON e.enrollment_id=a.enrollment_id
          JOIN student s ON s.student_id=e.student_id
          JOIN course c ON c.course_id=e.course_id
          ORDER BY a.attendance_percentage
        """)
        st.dataframe(att,use_container_width=True,hide_index=True)
        st.warning("Attendance below 75% should be reviewed according to institutional policy.")
    with tab4:
        st.write("Feedback is stored as flexible MongoDB documents.")
        try:
            client=MongoClient(os.getenv("MONGO_URI","mongodb://localhost:27017/"),serverSelectionTimeoutMS=2000)
            client.admin.command("ping")
            db=client[os.getenv("MONGO_DB","student_performance_feedback")]
            feedback=list(db.student_feedback.find({},{"_id":0}).sort("submitted_at",-1))
            st.dataframe(pd.DataFrame(feedback),use_container_width=True,hide_index=True)
            client.close()
        except Exception as e:
            st.info("MongoDB is not connected yet. Start MongoDB and import the sample feedback JSON. Details: "+str(e))
except Exception as e:
    st.error("Could not connect to MySQL or load the schema.")
    st.code(str(e))
    st.markdown("**Setup:** Run `sql/01_schema.sql`, then `sql/02_sample_data.sql`. Configure database environment variables and restart this app.")
