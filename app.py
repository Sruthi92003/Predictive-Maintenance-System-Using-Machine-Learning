import streamlit as st
import pickle
import numpy as np
import matplotlib.pyplot as plt

# Load trained model
model = pickle.load(open("maintenance_model.pkl", "rb"))

st.title("⚙ Predictive Maintenance System")

st.write("Enter Machine Sensor Values")

temperature = st.slider("Temperature", 0, 150, 50)
vibration = st.slider("Vibration", 0, 100, 20)
pressure = st.slider("Pressure", 0, 200, 80)
humidity = st.slider("Humidity", 0, 100, 40)
runtime_hours = st.slider("Runtime Hours", 0, 10000, 1000)
load_percentage = st.slider("Load Percentage", 0, 100, 50)
maintenance_history = st.slider("Maintenance History (count)", 0, 20, 2)

if st.button("Predict Failure"):

    features = np.array([[temperature, vibration, pressure, humidity,
                          runtime_hours, load_percentage, maintenance_history]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("⚠ Machine Failure Likely!")
    else:
        st.success("✅ Machine is Safe")

    # Plot graph
    st.subheader("Sensor Overview")

    values = [temperature, vibration, pressure, humidity,
              runtime_hours, load_percentage, maintenance_history]

    labels = ["Temp", "Vibration", "Pressure", "Humidity",
              "Runtime", "Load %", "Maint History"]

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_ylabel("Values")
    plt.xticks(rotation=45)
    st.pyplot(fig)
