# har_mobile_train.py
# Human Activity Recognition - Mobile Sensor Data (6 features)
# Author: Moni Monika

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle

print("🔹 Training HAR Model with 6 Features Started")

# -----------------------------
# STEP 1: Load Your CSV Data
# -----------------------------
# Use first 6 columns (accelerometer + gyroscope)
sitting_data = pd.read_csv("sit_acce.csv").iloc[:, 0:6]  # 6 features
walking_data = pd.read_csv("walk_acce.csv").iloc[:, 0:6]  # 6 features

# Combine data
X = pd.concat([sitting_data, walking_data], ignore_index=True)

# Create labels: 0 = Sitting, 1 = Walking
y = np.array([0]*len(sitting_data) + [1]*len(walking_data))

print(f"✅ Data Loaded. Total samples: {len(X)}")

# -----------------------------
# STEP 2: Scaling
# -----------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Save scaler
pickle.dump(scaler, open("HAR_mobile_scaler.pkl", "wb"))
print("✅ Scaler saved as HAR_mobile_scaler.pkl")

# -----------------------------
# STEP 3: Train Random Forest Model
# -----------------------------
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_scaled, y)
print("✅ Model Training Completed")

# -----------------------------
# STEP 4: Evaluate
# -----------------------------
y_pred = model.predict(X_scaled)
accuracy = accuracy_score(y, y_pred)
print(f"🎯 Training Accuracy: {accuracy*100:.2f} %\n")
print("📊 Classification Report:")
print(classification_report(y, y_pred))
print("🧾 Confusion Matrix:")
print(confusion_matrix(y, y_pred))

# -----------------------------
# STEP 5: Save Model
# -----------------------------
pickle.dump(model, open("HAR_mobile_model.pkl", "wb"))
print("✅ Model saved as HAR_mobile_model.pkl")
