import pandas as pd
import os
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error

# ---------------------------------------------------
# PATHS
# ---------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "clean_parking_data.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "parking_model_v2.pkl"
)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

print("Loading cleaned dataset...")

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded.")

# ---------------------------------------------------
# ENCODE PARKING FACILITY
# ---------------------------------------------------

encoder = LabelEncoder()

df["facility_id"] = encoder.fit_transform(
    df["SystemCodeNumber"]
)

# Save encoder for later use
ENCODER_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "facility_encoder.pkl"
)

joblib.dump(encoder, ENCODER_PATH)

# ---------------------------------------------------
# FEATURES
# ---------------------------------------------------

X = df[
    [
        "facility_id",
        "day",
        "hour",
        "month",
        "weekend",
        "Capacity"
    ]
]

# ---------------------------------------------------
# TARGET
# ---------------------------------------------------

y = df["occupancy_percentage"]

# ---------------------------------------------------
# SPLIT DATA
# ---------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ---------------------------------------------------
# CREATE MODEL
# ---------------------------------------------------

model = RandomForestRegressor(

    n_estimators=300,

    max_depth=20,

    random_state=42,

    n_jobs=-1
)

# ---------------------------------------------------
# TRAIN
# ---------------------------------------------------

print("Training Random Forest...")

model.fit(
    X_train,
    y_train
)

print("Training Complete.")

# ---------------------------------------------------
# PREDICT
# ---------------------------------------------------

predictions = model.predict(
    X_test
)

# ---------------------------------------------------
# EVALUATION
# ---------------------------------------------------

mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

print()

print("="*50)

print("MODEL RESULTS")

print("="*50)

print(f"MAE  : {mae:.2f}")

print(f"RMSE : {rmse:.2f}")

print()

# ---------------------------------------------------
# SAVE MODEL
# ---------------------------------------------------

joblib.dump(
    model,
    MODEL_PATH
)

print("New model saved successfully.")

print()

print(MODEL_PATH)