import joblib
import streamlit as st
import numpy as np

# Load model
model = joblib.load("student_analysis2.pkl")

# Page settings
st.set_page_config(page_title="Student Analysis", page_icon="🎓", layout="centered")

st.title("🎓 Student Performance Prediction")
st.markdown("Fill in the student details below to predict **GPA & Grade**.")

# ----------------- INPUT SECTION -----------------

st.markdown("### 📑 Basic Information")
col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Enter Age", min_value=10, max_value=100, step=1)
with col2:
    gender = st.selectbox("Select Gender", ["Female", "Male"])
    gender_value = 0 if gender == "Female" else 1

st.markdown("### 📘 Academics")
col3, col4 = st.columns(2)
with col3:
    study_hrs = st.slider("Study Hours per Day", 0, 12, 5)
with col4:
    absences = st.number_input("Number of Class Absences", min_value=0, max_value=100, step=1)

tutoring = st.radio("Tutoring", ["Yes", "No"])
tutoring_value = 1 if tutoring == "Yes" else 0

parent_support = st.selectbox("Parental Support", ["No support", "Very Low", "Low", "Moderate", "High"])
support_map = {"No support": 0, "Very Low": 1, "Low": 2, "Moderate": 3, "High": 4}
parent_value = support_map[parent_support]

st.markdown("### 🎭 Extracurriculars")
col5, col6 = st.columns(2)
with col5:
    extra_circular = st.radio("Extra-Curricular Activities", ["Yes", "No"])
    extra_circular_value = 1 if extra_circular == "Yes" else 0
    sports = st.radio("Sports Participation", ["Yes", "No"])
    sports_value = 1 if sports == "Yes" else 0
with col6:
    music_dance = st.radio("Music/Dance Participation", ["Yes", "No"])
    music_dance_value = 1 if music_dance == "Yes" else 0
    volunteering = st.radio("Volunteering", ["Yes", "No"])
    volunteering_value = 1 if volunteering == "Yes" else 0

# ----------------- PREDICTION -----------------

if st.button("🔮 Predict"):
    features = np.array([[age, gender_value, study_hrs, absences, tutoring_value,
                          parent_value, extra_circular_value, sports_value,
                          music_dance_value, volunteering_value]])

    prediction = model.predict(features)
    gpa = prediction[0][0]
    grade_class = prediction[0][1]

    # Round nicely
    gpa_rounded = round(round(gpa / 0.05) * 0.05, 2)
    #grade_class_rounded = float(round(grade_class))

    st.markdown("## 📊 Prediction Results")
    col7, col8 = st.columns(2)
    with col7:
        st.metric(label="Predicted GPA", value=gpa_rounded)
    #with col8:
        #st.metric(label="Predicted Grade", value=grade_class_rounded)
