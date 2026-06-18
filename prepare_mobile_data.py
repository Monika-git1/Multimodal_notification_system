import pandas as pd

# Load CSVs
sit_acc = pd.read_csv("sit_acce.csv")
walk_acc = pd.read_csv("walk_acce.csv")
sit_gyro = pd.read_csv("sit_gyro.csv")
walk_gyro = pd.read_csv("walk_gyro.csv")

# Combine accelerometer + gyroscope for each activity
sit_data = pd.concat([sit_acc, sit_gyro], axis=1)
walk_data = pd.concat([walk_acc, walk_gyro], axis=1)

# Add labels
sit_data['label'] = 0  # Sitting
walk_data['label'] = 1  # Walking

# Merge all data
full_data = pd.concat([sit_data, walk_data], axis=0).reset_index(drop=True)

# Save as single CSV for training
full_data.to_csv("mobile_har_data.csv", index=False)
print("✅ Mobile HAR CSV ready: mobile_har_data.csv")
