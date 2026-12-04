import streamlit as st
import joblib
import pandas as pd

# Load the trained machine learning model
model = joblib.load("model.pkl")

# Set up the application
st.set_page_config(page_title="Student Performance Predictor")

st.title("Student Performance Prediction System")
st.write("Enter the student's information below to predict their final exam performance.")

# Student information
age = st.number_input("Age", min_value=15, max_value=60, value=20)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

programme = st.selectbox(
    "Programme",
    ["Computer Science", "Computer Engineering", "Information Technology"]
)

attendance = st.number_input(
    "Attendance Percentage",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

study_hours = st.number_input(
    "Study Hours Per Week",
    min_value=0.0,
    max_value=100.0,
    value=10.0
)

previous_gpa = st.number_input(
    "Previous GPA",
    min_value=0.0,
    max_value=4.0,
    value=2.5
)

assignment_score = st.number_input(
    "Assignment Score",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)

internet_access = st.selectbox(
    "Internet Access",
    ["Yes", "No"]
)

participation = st.selectbox(
    "Participation Level",
    ["Medium", "High", "Low"]
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=0.0,
    max_value=24.0,
    value=7.0
)

# Prediction button
if st.button("Predict Student Performance"):

    input_data = pd.DataFrame([{
        "Age": age,
        "Gender": gender,
        "Programme": programme,
        "Attendance_Percent": attendance,
        "Study_Hours_Per_Week": study_hours,
        "Previous_GPA": previous_gpa,
        "Assignment_Score": assignment_score,
        "Internet_Access": internet_access,
        "Participation_Level": participation,
        "Sleep_Hours": sleep_hours
    }])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    if prediction[0] == "Pass":
        st.success("The student is predicted to PASS the final examination.")
    else:
        st.error("The student is predicted to FAIL the final examination.")