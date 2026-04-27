import streamlit as st
import joblib
import numpy as np

model = joblib.load("xgboost_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Predictive Maintenance System")

air = st.number_input("Air Temperature")
process = st.number_input("Process Temperature")
speed = st.number_input("Rotational Speed")
torque = st.number_input("Torque")
wear = st.number_input("Tool Wear")

type_l = st.selectbox("Type", ["L", "M", "H"])

L = 1 if type_l == "L" else 0
M = 1 if type_l == "M" else 0

data = np.array([[air, process, speed, torque, wear, L, M]])

data_scaled = scaler.transform(data)

if st.button("Predict"):
    pred = model.predict(data_scaled)

    if pred[0] == 1:
        st.error("Machine Failure")
    else:
        st.success("No Failure")