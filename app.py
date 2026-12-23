
import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("student_performance_model.pkl")

# App title
st.title("Student Performance Predictor")

st.write("Enter Student Details")

# Input fields
studytime = st.number_input(
    "Weekly Study Time (1-4)",
    min_value=1,
    max_value=4,
    value=2
)

absences = st.number_input(
    "Number of Absences",
    min_value=0,
    value=0
)

# Prediction button
if st.button("Predict Final Grade"):

    input_data = pd.DataFrame(
        [[studytime, absences]],
        columns=["studytime", "absences"]
    )

    prediction = model.predict(input_data)

    st.success(f"Predicted Final Grade: {prediction[0]:.2f} / 20")
