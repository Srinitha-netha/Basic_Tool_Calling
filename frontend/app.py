
import streamlit as st
import requests

st.title("Tool Calling Application")


# Tool Calling Dialog
@st.dialog("Tool Calling")
def tool_calling():

    question = st.text_input("Enter your question")

    if st.button("Submit"):

        if question:
            with st.spinner("Searching..."):

                response = requests.post(
                    "https://YOUR-RENDER-URL.onrender.com/web-search",
                    json={"question": question}
                )

                result = response.json()["result"]

                st.subheader("Answer")
                st.write(result["answer"])

        else:
            st.warning("Please enter a question.")


# Database Calling Dialog
@st.dialog("Database Calling")
def db_calling():

    st.write("Available Database Tables")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.popover("students"):
            st.write("name, email, marks, location")

    with col2:
        with st.popover("trainers"):
            st.write("trainer_id, name, email, subject")

    with col3:
        with st.popover("courses"):
            st.write("course_id, course_name, duration, fee")

    with col4:
        with st.popover("enrollments"):
            st.write("enrollment_id, student_email, course_id, enrollment_date, status")

    question = st.text_input("Enter your database question")

    if st.button("Submit"):

        if question:
            with st.spinner("Fetching database records..."):

                response = requests.post(
                    "https://YOUR-RENDER-URL.onrender.com/db-query",
                    json={"question": question}
                )

                data = response.json()
                result = data["result"]

                if result is None:
                    st.error("No result received from backend.")

                else:
                    st.subheader("Generated SQL")
                    st.code(result["generated_sql"], language="sql")

                    st.subheader("Database Results")
                    st.write(result["result"])

        else:
            st.warning("Please enter a question.")


# Main Page Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("Tool Calling", use_container_width=True):
        tool_calling()

with col2:
    if st.button("DB Calling", use_container_width=True):
        db_calling()
