# Real-Time Human Activity Recognition with Scaler
# Author: Moni Monika
# Project: IEEE Final Project

import pickle
import numpy as np
import time
from plyer import notification

print("🔹 Real-Time Human Activity Recognition Started")

# -----------------------------
# STEP 1: Load Pre-trained Model and Scaler
# -----------------------------
try:
    model = pickle.load(open("HAR_model.pkl", "rb"))
    print("✅ Model Loaded Successfully")
except FileNotFoundError:
    print("❌ Error: HAR_model.pkl not found. Train model first using har_final_project.py")
    exit()

try:
    scaler = pickle.load(open("HAR_scaler.pkl", "rb"))
    print("✅ Scaler Loaded Successfully")
except FileNotFoundError:
    print("❌ Error: HAR_scaler.pkl not found. Train model first using har_final_project.py")
    exit()

# -----------------------------
# STEP 2: Function to simulate live sensor data
# -----------------------------
def get_live_sensor_data():
    """
    Replace this function with your real sensor reading.
    Output: numpy array [1, 561] (for UCI HAR, 561 features)
    For now, we'll simulate random data with correct shape.
    """
    return np.random.rand(1, 561)  # Make sure it matches model n_features

# -----------------------------
# STEP 3: Real-Time Prediction Loop
# -----------------------------
try:
    while True:
        # Get live sensor data
        data = get_live_sensor_data()
        
        # Scale using saved scaler
        data_scaled = scaler.transform(data)
        
        # Predict activity
        activity = model.predict(data_scaled)
        activity_name = str(activity[0])

        # Print to console
        print("Current Activity:", activity_name)

        # Send desktop notification
        notification.notify(
            title="Activity Alert",
            message=f"You are now {activity_name}",
            timeout=2  # seconds
        )

        # Wait before next reading
        time.sleep(1)  # Adjust sampling rate here

except KeyboardInterrupt:
    print("\n🏁 Real-Time HAR Stopped by User")
