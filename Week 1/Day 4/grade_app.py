
import streamlit as st
import time

if "students" not in st.session_state:
    st.session_state.students = []

if "mode" not in st.session_state:
    st.session_state.mode = "add"

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "student_mark" not in st.session_state:
    st.session_state.student_mark = None

if "form_message" not in st.session_state:
    st.session_state.form_message = None


def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

def save_student():

    name = st.session_state.student_name.strip()
    mark = st.session_state.student_mark

    if not name.strip() and mark is None:
        st.session_state.form_message = "Please enter both student name and marks."
        return

    elif not name.strip():
        st.session_state.form_message = "Please enter student name."
        return

    elif mark is None:
        st.session_state.form_message = "Please enter student marks."
        return

    else:
        student = {
            "name": name,
            "mark": mark,
            "grade": get_grade(mark)
        }

        st.session_state.students.append(student)

        # Clear form fields
        st.session_state.student_name = ""
        st.session_state.student_mark = None

        st.session_state.form_message = "Student added successfully!"


# APPLICATION TITLE

st.title("Student Grade Management")


# TWO BUTTONS

col1, col2 = st.columns(2)

with col1:

    if st.button("Add Student", use_container_width=True):

        st.session_state.mode = "add"
        st.session_state.form_message = None
        st.rerun()


with col2:

    if st.button("Display Students", use_container_width=True):
        st.session_state.mode = "display"
        st.session_state.form_message = None
        st.rerun()


st.divider()

# ADD STUDENT MODE

if st.session_state.mode == "add":

    st.subheader("Add New Student")

    name = st.text_input(
        "Enter Student Name",
        key="student_name",
        placeholder="Enter name",

    )

    mark = st.number_input(
        "Enter Student Mark",
        min_value=0,
        max_value=100,
        step=1,
        value=None,
        placeholder="Enter marks",
        key="student_mark"
    )

    # SAVE BUTTON
    st.button(
        "Save Student",
        on_click=save_student
    )

    # SUCCESS / ERROR MESSAGE
    if st.session_state.form_message:

        if st.session_state.form_message == "Student added successfully!":

            st.success(st.session_state.form_message)

            time.sleep(2)

            st.session_state.form_message = None

            st.rerun()

        else:
            st.error(st.session_state.form_message)

# DISPLAY STUDENT MODE

elif st.session_state.mode == "display":

    st.subheader("Student Records")

    students = st.session_state.students

    if students:

        # Display student table
        st.dataframe(
            students,
            use_container_width=True
        )

        # Total students
        st.write("Total Students:", len(students))

        # Extract marks
        marks = [student["mark"] for student in students]

        # Calculate statistics
        average = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)

        # Display performance
        st.subheader("Student Performance")

        col1, col2, col3 = st.columns(3)

        col1.metric("Average Marks", round(average, 2))
        col2.metric("Highest Marks", highest)
        col3.metric("Lowest Marks", lowest)

    else:

        st.warning("No student records available.")
