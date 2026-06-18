# Human Activity Recognition - Real-Time Mobile Sensor Data
# Author: Moni Monika

import pickle
import numpy as np
import time
from plyer import notification  # For desktop notifications

print("🔹 Real-Time HAR Started")

# -----------------------------
# STEP 1: Load Model + Scaler
# -----------------------------
model = pickle.load(open("HAR_mobile_model.pkl", "rb"))
scaler = pickle.load(open("HAR_mobile_scaler.pkl", "rb"))
print("✅ Model and Scaler Loaded")

# -----------------------------
# STEP 2: Simulate / Replace with real sensor input
# -----------------------------
def get_live_sensor_data():
    """
    Replace this function with actual phone sensor reading
    Output shape: (1, 6) -> acc_x, acc_y, acc_z, gyro_x, gyro_y, gyro_z
    """
    # Random simulated data for testing
    return np.random.rand(1, 6)

# -----------------------------
# STEP 3: Real-Time Prediction Loop
# -----------------------------
try:
    while True:
        data = get_live_sensor_data()
        data_scaled = scaler.transform(data)
        activity = model.predict(data_scaled)
        activity_name = "Sitting" if activity[0] == 0 else "Walking"

        # Print current activity
        print("Current Activity:", activity_name)

        # Send desktop notification
        notification.notify(
            title="Activity Alert",
            message=f"You are now {activity_name}",
            timeout=2
        )

        time.sleep(1)  # Sampling rate

except KeyboardInterrupt:
    print("\n🏁 Real-Time HAR Stopped by User")
