# app.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime, timedelta

# -----------------------------
# Vehicle Data Simulation
# -----------------------------
def generate_vehicle_data(num_points=50):
    """Simulate vehicle sensor data"""
    timestamps = [datetime.now() - timedelta(minutes=i*5) for i in range(num_points)][::-1]
    
    df = pd.DataFrame({
        "timestamp": timestamps,
        "speed": np.random.normal(60, 15, num_points).clip(0, 120),
        "battery": np.random.normal(80, 10, num_points).clip(20, 100),
        "temperature": np.random.normal(75, 10, num_points).clip(20, 120),
        "engine_health": np.random.uniform(0.5, 1.0, num_points)
    })
    return df

# -----------------------------
# Streamlit Dashboard
# -----------------------------
st.set_page_config(page_title="EV Predictive Maintenance", layout="wide")
st.title("🚗 AI Predictive Maintenance System for EVs")

# Sidebar - Simulation Settings
st.sidebar.header("Simulation Settings")
num_points = st.sidebar.slider("Number of data points", 10, 200, 50)

# Generate vehicle data
df = generate_vehicle_data(num_points)
st.subheader("Vehicle Sensor Data")
st.dataframe(df)

# Speed Chart
st.subheader("Speed over Time")
fig_speed = px.line(df, x="timestamp", y="speed", title="Vehicle Speed (km/h)")
st.plotly_chart(fig_speed, use_container_width=True)

# Battery Chart
st.subheader("Battery Level over Time")
fig_battery = px.line(df, x="timestamp", y="battery", title="Battery %")
st.plotly_chart(fig_battery, use_container_width=True)

# Temperature Chart
st.subheader("Temperature over Time")
fig_temp = px.line(df, x="timestamp", y="temperature", title="Temperature (°C)")
st.plotly_chart(fig_temp, use_container_width=True)

# Engine Health
st.subheader("Engine Health Overview")
avg_health = df["engine_health"].mean()
st.metric("Average Engine Health", f"{avg_health:.2f} / 1.0")

# Predictive Maintenance Alert
st.subheader("Predictive Maintenance Alert")
alert_threshold = 0.7
if avg_health < alert_threshold:
    st.error("⚠️ Maintenance Required: Engine health below threshold!")
else:
    st.success("✅ Vehicle in good condition")
