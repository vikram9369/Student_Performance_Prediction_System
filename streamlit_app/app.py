import streamlit as st
import joblib
import pandas as pd

# Page Title
st.set_page_config(page_title="Student Grade Prediction", layout="centered")

st.title("🎓 Student Grade Prediction System")
st.write("Enter the student details below to predict the final grade.")
# Student Inputs

studytime = st.slider("Study Time (1-4)", 1, 4, 2)
failures = st.slider("Previous Failures", 0, 4, 0)
absences = st.number_input("Number of Absences", min_value=0, max_value=100, value=0)

G1 = st.number_input("First Period Grade (G1)", 0.0, 20.0, 10.0)
G2 = st.number_input("Second Period Grade (G2)", 0.0, 20.0, 10.0)
# Load Random Forest Model
from pathlib import Path

from pathlib import Path

MODEL_PATH = Path(__file__).parent.parent / "Model" / "final_student_grade_model.pkl"
model = joblib.load(MODEL_PATH)

# Prediction Button
if st.button("Predict Final Grade"):
    input_data = pd.DataFrame({
        "studytime": [studytime],
        "failures": [failures],
        "absences": [absences],
        "G1": [G1],
        "G2": [G2]
    })
    #st.write(input_data.columns.tolist())
    prediction = model.predict(input_data)[0]
    prediction=max(0,min(20,prediction))

    st.success(f"🎯 Predicted Final Grade: {prediction:.2f}")