
import streamlit as st
import pandas as pd
import joblib


# Load trained model
model = joblib.load("RainfallModle.pkl")

# Page config
st.set_page_config(page_title="Rainfall Prediction", page_icon="🌧️", layout="centered")

# Title
st.title("🌧️ Rainfall Prediction System")
st.write("Enter weather information to predict rainfall.")

# Input fields
pressure = st.number_input("Pressure", value=1015.9)
dewpoint = st.number_input("Dew Point", value=19.9)
humidity = st.number_input("Humidity", value=10.9)
cloud = st.number_input("Cloud", value=85)
sunshine = st.number_input("Sunshine", value=91)
winddirection = st.number_input("Wind Direction", value=13.5)
windspeed = st.number_input("Wind Speed", value=80)

# Prediction button
if st.button("Predict Rainfall"):

    input_data = pd.DataFrame([[pressure, dewpoint, humidity, cloud, sunshine, winddirection, windspeed]],
                              columns=[
                                  'pressure',
                                  'dewpoint',
                                  'humidity',
                                  'cloud',
                                  'sunshine',
                                  'winddirection',
                                  'windspeed'
                              ])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("🌧️ Rainfall Predicted")
    else:
        st.warning("☀️ No Rainfall Predicted")
