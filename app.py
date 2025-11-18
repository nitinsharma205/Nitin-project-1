import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("final_model.pkl")

st.title("Diabetes Prediction App")

st.write("Enter the patient details below:")

# Taking inputs
preg = st.number_input("Pregnancies", 0)
glucose = st.number_input("Glucose Level", 0)
bp = st.number_input("Blood Pressure", 0)
skin = st.number_input("Skin Thickness", 0)
insulin = st.number_input("Insulin Level", 0)
bmi = st.number_input("BMI", 0.0)
dpf = st.number_input("Diabetes Pedigree Function", 0.0)
age = st.number_input("Age", 0)

# Prediction button
if st.button("Predict"):
    data = np.array([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])
    result = model.predict(data)
    
    if result[0] == 1:
        st.error("🚨 Patient is likely to have Diabetes!")
    else:
        st.success("✅ Patient is NOT likely to have Diabetes.")
