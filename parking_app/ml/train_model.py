import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
import os


# GET CURRENT DIRECTORY
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# DATASET PATH
dataset_path = os.path.join(BASE_DIR, 'dataset', 'parking_data.csv')

# READ CSV DATASET
data = pd.read_csv(dataset_path)

# INPUT FEATURES
X = data[['day', 'hour']]

# TARGET OUTPUT
y = data['occupied_slots']

# SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# CREATE RANDOM FOREST MODEL
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# TRAIN MODEL
model.fit(X_train, y_train)

# MAKE TEST PREDICTIONS
predictions = model.predict(X_test)

# EVALUATE MODEL
mae = mean_absolute_error(y_test, predictions)

print(f"Model Mean Absolute Error: {mae}")

# SAVE MODEL
model_path = os.path.join(BASE_DIR, 'ml', 'parking_model.pkl')

joblib.dump(model, model_path)

print("Model trained and saved successfully.")