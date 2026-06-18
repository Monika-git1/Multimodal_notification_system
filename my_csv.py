import pandas as pd
import numpy as np

# Number of samples
n_samples = 100

# ---------------- Sitting Data ----------------
sit_acc = pd.DataFrame({
    'acc_x': np.random.normal(0, 0.05, n_samples),
    'acc_y': np.random.normal(0, 0.05, n_samples),
    'acc_z': np.random.normal(9.8, 0.05, n_samples)  # gravity
})
sit_gyro = pd.DataFrame({
    'gyro_x': np.random.normal(0, 0.01, n_samples),
    'gyro_y': np.random.normal(0, 0.01, n_samples),
    'gyro_z': np.random.normal(0, 0.01, n_samples)
})

sit_acc.to_csv("sit_acce.csv", index=False)
sit_gyro.to_csv("sit_gyro.csv", index=False)

# ---------------- Walking Data ----------------
walk_acc = pd.DataFrame({
    'acc_x': np.random.normal(0, 1, n_samples),
    'acc_y': np.random.normal(0, 1, n_samples),
    'acc_z': np.random.normal(9.8, 0.5, n_samples)
})
walk_gyro = pd.DataFrame({
    'gyro_x': np.random.normal(0, 0.5, n_samples),
    'gyro_y': np.random.normal(0, 0.5, n_samples),
    'gyro_z': np.random.normal(0, 0.5, n_samples)
})

walk_acc.to_csv("walk_acce.csv", index=False)
walk_gyro.to_csv("walk_gyro.csv", index=False)

print("✅ Example CSVs created: sit_acce.csv, sit_gyro.csv, walk_acce.csv, walk_gyro.csv")
