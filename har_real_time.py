# har_real_time.py (Fixed for 6 features)
# Real-Time Human Activity Recognition with your phone's accelerometer & gyroscope
# Author: Moni Monika

import pickle
import numpy as np
import time
from plyer import notification
from sklearn.preprocessing import StandardScaler
import pandas as pd

print("🔹 Real-Time Human Activity Recognition Started")

# -----------------------------
# STEP 1: Load Pre-trained Model & Scaler
# -----------------------------
try:
    model = pickle.load(open("HAR_model.pkl", "rb"))
    scaler = pickle.load(open("HAR_scaler.pkl", "rb"))  # Make sure to save scaler during training
    print("✅ Model and Scaler Loaded Successfully")
except FileNotFoundError:
    print("❌ Error: Model or Scaler not found. Train model first with 6-feature dataset.")
    exit()

# -----------------------------
# STEP 2: Function to read latest sensor data from CSV
# -----------------------------
def get_live_sensor_data():
    """
    Reads the last row from live_data.csv
    CSV must have columns: acc_x, acc_y, acc_z, gyro_x, gyro_y, gyro_z
    """
    try:
        data = pd.read_csv("live_data.csv")
        last_row = data.iloc[-1].values.reshape(1, 6)
        last_row_scaled = scaler.transform(last_row)
        return last_row_scaled
    except Exception as e:
        print("❌ Error reading CSV:", e)
        return np.zeros((1, 6))  # fallback zeros

# -----------------------------
# STEP 3: Real-Time Prediction Loop
# -----------------------------
try:
    while True:
        data = get_live_sensor_data()
        activity = model.predict(data)
        activity_name = str(activity[0])

        # Print to console
        print("Current Activity:", activity_name)

        # Send desktop notification
        notification.notify(
            title="Activity Alert",
            message=f"You are now {activity_name}",
            timeout=2  # seconds
        )

        # Wait before next reading (sampling rate)
        time.sleep(1)

except KeyboardInterrupt:
    print("\n🏁 Real-Time HAR Stopped by User")
