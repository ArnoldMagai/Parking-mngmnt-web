import os
import sys
import django
import joblib
import pandas as pd
from datetime import datetime, timedelta

# GET CURRENT DIRECTORY
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# PROJECT ROOT
PROJECT_ROOT = os.path.dirname(os.path.dirname(CURRENT_DIR))

# ADD ROOT TO PATH
sys.path.append(PROJECT_ROOT)

# DJANGO SETTINGS
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'parking_system.settings')

# INITIALIZE DJANGO
django.setup()

from parking_app.models import OccupancyPrediction

# LOAD MODEL
model_path = os.path.join(CURRENT_DIR, 'parking_model.pkl')

model = joblib.load(model_path)

# CLEAR OLD PREDICTIONS
OccupancyPrediction.objects.all().delete()

# TOTAL PARKING SLOTS
TOTAL_SLOTS = 6

# DAY NAMES
days = [
    'Monday',
    'Tuesday',
    'Wednesday',
    'Thursday',
    'Friday',
    'Saturday',
    'Sunday'
]

# CURRENT DATE/TIME
now = datetime.now()

# GENERATE 7 DAYS OF PREDICTIONS
for day_offset in range(7):

    current_day = now + timedelta(days=day_offset)

    day_number = current_day.weekday()

    # GENERATE HOURLY PREDICTIONS
    for hour in range(24):

        # SKIP PAST HOURS FOR TODAY
        if day_offset == 0 and hour < now.hour:
            continue

        # CREATE FUTURE TIME
        future_time = current_day.replace(
            hour=hour,
            minute=0,
            second=0,
            microsecond=0
        )

        # INPUT DATA
        input_data = pd.DataFrame({
            'day': [day_number],
            'hour': [hour]
        })

        # MODEL PREDICTION
        predicted_slots = model.predict(input_data)[0]

        # ROUND VALUE
        predicted_slots = round(predicted_slots)

        # LIMIT RANGE
        predicted_slots = max(0, min(predicted_slots, TOTAL_SLOTS))

        # CONVERT TO PERCENTAGE
        percentage = int((predicted_slots / TOTAL_SLOTS) * 100)

        # OCCUPANCY LEVEL
        if percentage >= 90:
            level = 'Very High'
        elif percentage >= 75:
            level = 'High'
        elif percentage >= 50:
            level = 'Medium'
        else:
            level = 'Low'

        # SAVE TO DATABASE
        OccupancyPrediction.objects.create(
            day_of_week=days[day_number],
            time_slot=future_time.strftime('%I:%M %p'),
            occupancy_level=level,
            percentage=percentage
        )

print("Weekly predictions generated successfully.") 