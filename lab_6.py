import streamlit as st
import pandas as pd

st.title("Student Marks Dashboard")
FILE = "students.csv"

st.sidebar.header("Add Student")                                   # sidebar
name = st.sidebar.text_input("Name")                               # text input
course = st.sidebar.selectbox("Course", ["BCA", "BBA", "BCom", "MCA"])  # select box
level = st.sidebar.radio("Level", ["UG", "PG"])                    # radio button
marks = st.sidebar.slider("Marks", 0, 100, 50)                     # slider
show_chart = st.sidebar.checkbox("Show chart", True)               # checkbox

if st.sidebar.button("Add"):                                       # button
    if name == "":
        st.sidebar.error("Please enter a name")
    else:
        new = pd.DataFrame([[name, course, level, marks]], columns=["Name", "Course", "Level", "Marks"])
        old = pd.read_csv(FILE)                                    # read existing data
        pd.concat([old, new]).to_csv(FILE, index=False)
        st.success("Student added!")
        with st.container(border=True):                            # container
            st.write(f"**Name:** {name}")
            st.write(f"**Course:** {course} ({level})")
            st.write(f"**Marks:** {marks}")

df = pd.read_csv(FILE)                                             # read CSV

col1, col2, col3 = st.columns(3)                                   # columns
col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df["Marks"].mean(), 1))
col3.metric("Highest Marks", df["Marks"].max())

with st.expander("View Student Data", expanded=True):              # expander
    st.dataframe(df)                                               # table

if show_chart:
    st.subheader("Marks of Each Student")
    st.bar_chart(df.set_index("Name")["Marks"])                    # bar chart

#streamlit run lab_6.py