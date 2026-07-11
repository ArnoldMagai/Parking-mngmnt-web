import pandas as pd
import os

# -----------------------------
# PROJECT PATHS
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "dataset.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "clean_parking_data.csv"
)

# -----------------------------
# LOAD DATASET
# -----------------------------
print("Loading Birmingham dataset...")

df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully.")

# -----------------------------
# DATASET INFORMATION
# -----------------------------
print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nFirst Five Rows:")
print(df.head())

# -----------------------------
# REMOVE DUPLICATES
# -----------------------------
duplicates = df.duplicated().sum()

print(f"\nDuplicate rows: {duplicates}")

df = df.drop_duplicates()

# -----------------------------
# REMOVE MISSING VALUES
# -----------------------------
print("\nMissing Values:")

print(df.isnull().sum())

df = df.dropna()

# -----------------------------
# CONVERT DATE
# -----------------------------
df["LastUpdated"] = pd.to_datetime(df["LastUpdated"])

# -----------------------------
# FEATURE ENGINEERING
# -----------------------------
df["day"] = df["LastUpdated"].dt.dayofweek

df["hour"] = df["LastUpdated"].dt.hour

df["month"] = df["LastUpdated"].dt.month

df["weekend"] = (
    df["day"] >= 5
).astype(int)

# -----------------------------
# OCCUPANCY PERCENTAGE
# -----------------------------
df["occupancy_percentage"] = (
    df["Occupancy"] /
    df["Capacity"]
) * 100

# -----------------------------
# SAVE CLEAN DATASET
# -----------------------------
df.to_csv(
    OUTPUT_PATH,
    index=False
)

print("\nClean dataset saved successfully.")

print("\nSaved to:")

print(OUTPUT_PATH)

print("\nFinal Dataset Shape:")

print(df.shape)