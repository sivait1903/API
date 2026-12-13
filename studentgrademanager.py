import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade Manager")
st.title("Student Grade Manager")

# Streamlit reruns the file on every click, so keep the list in session_state
if "students" not in st.session_state:
    st.session_state.students = []      # list of (name, mark) pairs; duplicates allowed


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


menu = st.sidebar.radio("Menu", ["Add student", "Show results"])

if menu == "Add student":
    st.subheader("Add a student")
    with st.form("add_form", clear_on_submit=True):
        name = st.text_input("Student name")
        mark_text = st.text_input("Mark (0 to 100)")
        submitted = st.form_submit_button("Add")

    if submitted:
        name = name.strip()
        if name == "" or not name.replace(" ", "").isalpha():
            st.error("Name must contain letters only (no numbers or symbols).")
        else:
            try:
                mark = float(mark_text)
            except ValueError:
                st.error("Mark must be a number, for example 85.")
            else:
                if mark < 0 or mark > 100:
                    st.error("Mark must be between 0 and 100.")
                else:
                    st.session_state.students.append((name, mark))
                    st.success(f"Added {name} with mark {mark:g}.")

    st.caption(f"Students added so far: {len(st.session_state.students)}")

else:
    st.subheader("Results")
    students = st.session_state.students

    if not students:
        st.warning("No students yet. Add some first.")
    else:
        table = pd.DataFrame(
            [(n, m, get_grade(m)) for n, m in students],
            columns=["Name", "Mark", "Grade"],
        )
        table.index = table.index + 1          # start numbering at 1
        st.dataframe(table, use_container_width=True)

        marks = [m for _, m in students]
        col1, col2, col3 = st.columns(3)
        col1.metric("Average", f"{sum(marks) / len(marks):.1f}")
        col2.metric("Highest", f"{max(marks):g}")
        col3.metric("Lowest", f"{min(marks):g}")

    if students and st.button("Clear all students"):
        st.session_state.students = []
        st.rerun()