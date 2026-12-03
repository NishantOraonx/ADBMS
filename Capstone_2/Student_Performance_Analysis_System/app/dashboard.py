
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from analysis import get_student_performance
from mongodb_connection import get_mongodb_connection

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Dashboard title
st.title("🎓 Student Performance Analysis System")
st.markdown("### Academic Performance Dashboard")

# Load student data
try:
    df = get_student_performance()

    if df.empty:
        st.warning("No student records found.")
        st.stop()

    # KPI metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", len(df))
    col2.metric("Class Average", round(df["average_marks"].mean(), 2))
    col3.metric("Highest Average", df["average_marks"].max())
    col4.metric("Lowest Average", df["average_marks"].min())

    st.divider()

    # Department Filter
    st.subheader("📋 Student Performance Records")

    departments = ["All Departments"] + sorted(
        df["department_name"].dropna().unique().tolist()
    )

    selected_department = st.selectbox(
        "Filter by Department",
        departments
    )

    if selected_department == "All Departments":
        filtered_df = df
    else:
        filtered_df = df[
            df["department_name"] == selected_department
            ]

    st.dataframe(filtered_df, use_container_width=True)

    # Charts
    st.subheader("📊 Performance Analysis")

    chart1, chart2 = st.columns(2)

    with chart1:
        st.write("Average Marks by Student")

        fig, ax = plt.subplots()
        ax.bar(filtered_df["student_name"], filtered_df["average_marks"])
        ax.set_xlabel("Student")
        ax.set_ylabel("Average Marks")
        ax.tick_params(axis="x", rotation=45)
        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    with chart2:
        st.write("Subjects Passed by Student")

        fig, ax = plt.subplots()
        ax.bar(filtered_df["student_name"], filtered_df["subjects_passed"])
        ax.set_xlabel("Student")
        ax.set_ylabel("Subjects Passed")
        ax.tick_params(axis="x", rotation=45)
        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    # Department analysis
    st.subheader("🏫 Department Performance")

    department_data = filtered_df.groupby(
        "department_name"
    )["average_marks"].mean().reset_index()

    st.bar_chart(
        department_data.set_index("department_name")
    )

    # MongoDB Student Feedback Analysis
    st.divider()
    st.subheader("💬 Student Feedback Analysis")

    mongo_client = None

    try:
        mongo_client, mongo_db = get_mongodb_connection()

        collection = mongo_db["student_feedback"]

        feedback_records = list(
            collection.find({}, {"_id": 0})
        )

        if feedback_records:
            feedback_df = pd.DataFrame(feedback_records)

            # Feedback metrics
            avg_rating = pd.to_numeric(
                feedback_df["rating"], errors="coerce"
            ).mean()

            positive = (
                feedback_df["sentiment"] == "Positive"
            ).sum()

            negative = (
                feedback_df["sentiment"] == "Negative"
            ).sum()

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Feedback", len(feedback_df))
            col2.metric("Average Rating", round(avg_rating, 2))
            col3.metric("Positive Feedback", int(positive))
            col4.metric("Negative Feedback", int(negative))

            st.write("### Student Feedback Records")
            st.dataframe(feedback_df, use_container_width=True)

            # Sentiment chart
            st.write("### Feedback Sentiment Distribution")

            sentiment_counts = (
                feedback_df["sentiment"].value_counts()
            )

            st.bar_chart(sentiment_counts)

        else:
            st.info("No feedback records found.")

    except Exception as mongo_error:
        st.warning(f"MongoDB Feedback Error: {mongo_error}")

    finally:
        if mongo_client is not None:
            mongo_client.close()

    # Download report
    st.subheader("📥 Download Student Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download CSV Report",
        data=csv,
        file_name="student_performance_report.csv",
        mime="text/csv"
    )

except Exception as error:
    st.error(f"Dashboard Error: {error}")
