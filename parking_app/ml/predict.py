import os
import sys
import django
import joblib
import pandas as pd
from datetime import datetime, timedelta

# -----------------------------------
# PROJECT PATH
# -----------------------------------
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(CURRENT_DIR))

sys.path.append(PROJECT_ROOT)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "parking_system.settings")

django.setup()

from parking_app.models import ParkingFacility, OccupancyPrediction

# -----------------------------------
# LOAD MODEL
# -----------------------------------
MODEL_PATH = os.path.join(CURRENT_DIR, "parking_model_v2.pkl")

model = joblib.load(MODEL_PATH)

# -----------------------------------
# DELETE OLD PREDICTIONS
# -----------------------------------
OccupancyPrediction.objects.all().delete()

print("Old predictions deleted.")

# -----------------------------------
# CURRENT DATE
# -----------------------------------
now = datetime.now()

# -----------------------------------
# GET ALL FACILITIES
# -----------------------------------
facilities = ParkingFacility.objects.all()

print(f"Generating predictions for {facilities.count()} facilities...")

# -----------------------------------
# GENERATE PREDICTIONS
# -----------------------------------
for facility in facilities:

    for day_offset in range(7):

        future_day = now + timedelta(days=day_offset)

        day = future_day.weekday()

        for hour in range(24):

            if day_offset == 0 and hour < now.hour:
                continue

            input_data = pd.DataFrame({
                "day": [day],
                "hour": [hour],
                "month": [future_day.month],
                "weekend": [1 if day >= 5 else 0],
                "Capacity": [facility.total_slots],
            })

            predicted = model.predict(input_data)[0]

            predicted = max(0, min(predicted, 100))

            percentage = int(round(predicted))

            if percentage >= 90:
                level = "Very High"
            elif percentage >= 75:
                level = "High"
            elif percentage >= 50:
                level = "Medium"
            else:
                level = "Low"

            OccupancyPrediction.objects.create(
                facility=facility,
                day_of_week=future_day.strftime("%A"),
                time_slot=f"{hour:02d}:00",
                occupancy_level=level,
                percentage=percentage,
            )

print("Predictions generated successfully.")