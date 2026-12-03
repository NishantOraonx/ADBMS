
import pandas as pd
from mysql_connection import get_mysql_connection


def get_student_performance():
    connection = get_mysql_connection()

    query = """
        SELECT
            s.roll_no,
            s.student_name,
            d.department_name,
            COUNT(m.marks_id) AS subjects_attempted,
            ROUND(AVG(m.total_marks), 2) AS average_marks,
            SUM(CASE
                WHEN m.result_status = 'PASS' THEN 1
                ELSE 0
            END) AS subjects_passed
        FROM student s
        INNER JOIN department d
            ON s.department_id = d.department_id
        INNER JOIN enrollment e
            ON s.student_id = e.student_id
        INNER JOIN marks m
            ON e.enrollment_id = m.enrollment_id
        GROUP BY
            s.student_id,
            s.roll_no,
            s.student_name,
            d.department_name
        ORDER BY average_marks DESC
    """

    try:
        df = pd.read_sql(query, connection)
        return df

    finally:
        connection.close()


def display_analysis():
    df = get_student_performance()

    print("\n===== STUDENT PERFORMANCE ANALYSIS =====\n")

    if df.empty:
        print("No student records found.")
        return

    print(df.to_string(index=False))

    print("\n===== CLASS SUMMARY =====")
    print("Total students:", len(df))
    print("Class average:", round(df["average_marks"].mean(), 2))
    print("Highest average:", df["average_marks"].max())
    print("Lowest average:", df["average_marks"].min())


if __name__ == "__main__":
    display_analysis()
