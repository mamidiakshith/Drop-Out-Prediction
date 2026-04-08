import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("best_model.pkl")

st.title("Student Dropout Prediction App")
st.write("Enter the student's academic and background details below.")

# Inputs with help text
marital_status = st.number_input(
    "Marital Status",
    min_value=0,
    help="Enter marital status code. Example: 1 = single, 2 = married"
)

application_mode = st.number_input(
    "Application Mode",
    min_value=0,
    help="Enter the application method code used during admission. Example: 1, 6, 8"
)

application_order = st.number_input(
    "Application Order",
    min_value=0,
    help="Priority/order in which the student applied. Example: 1 = first choice"
)

course = st.number_input(
    "Course",
    min_value=0,
    help="Enter the course/program code. Example: 2, 11, 15"
)

attendance = st.number_input(
    "Daytime / Evening Attendance",
    min_value=0,
    help="Enter 1 for daytime, 0 for evening"
)

previous_qualification = st.number_input(
    "Previous Qualification",
    min_value=0,
    help="Code for previous education level. Example: 1 = high school"
)

mother_qualification = st.number_input(
    "Mother's Qualification",
    min_value=0,
    help="Enter qualification code. Example: 1, 13, 22"
)

father_occupation = st.number_input(
    "Father's Occupation",
    min_value=0,
    help="Occupation code. Example: 4, 10"
)

displaced = st.number_input(
    "Displaced",
    min_value=0,
    max_value=1,
    help="1 = Yes, 0 = No"
)

special_needs = st.number_input(
    "Educational Special Needs",
    min_value=0,
    max_value=1,
    help="1 = Yes, 0 = No"
)

debtor = st.number_input(
    "Debtor",
    min_value=0,
    max_value=1,
    help="1 = Student has pending dues, 0 = No"
)

tuition_fees = st.number_input(
    "Tuition Fees Up To Date",
    min_value=0,
    max_value=1,
    help="1 = Paid, 0 = Not paid"
)

gender = st.number_input(
    "Gender",
    min_value=0,
    max_value=1,
    help="1 = Male, 0 = Female"
)

scholarship_holder = st.number_input(
    "Scholarship Holder",
    min_value=0,
    max_value=1,
    help="1 = Yes, 0 = No"
)

age = st.number_input(
    "Age At Enrollment",
    min_value=15,
    max_value=100,
    help="Enter student's age at the time of joining"
)

international = st.number_input(
    "International Student",
    min_value=0,
    max_value=1,
    help="1 = Yes, 0 = No"
)

pca_feature = st.number_input(
    "Academic Performance Score (PCA)",
    help="Enter the PCA score from semester performance. Example: -21.11, 2.51"
)

if st.button("Predict"):
    input_data = np.array([[
        marital_status,
        application_mode,
        application_order,
        course,
        attendance,
        previous_qualification,
        mother_qualification,
        father_occupation,
        displaced,
        special_needs,
        debtor,
        tuition_fees,
        gender,
        scholarship_holder,
        age,
        international,
        pca_feature
    ]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Student is likely to Dropout")
    else:
        st.success("Student is likely to Continue")