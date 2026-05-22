from django.utils import timezone
import os
import sys
import django
import random
import time
import uuid

# CURRENT FILE DIRECTORY
CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

# PROJECT ROOT DIRECTORY
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

# ADD ROOT TO PYTHON PATH
sys.path.append(PROJECT_ROOT)

# DJANGO SETTINGS
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'parking_system.settings'
)

# INITIALIZE DJANGO
django.setup()

from parking_app.models import (
    ParkingSlot,
    OccupancyHistory,
    Vehicle,
)

print("Simulator started...")

while True:

    slots = ParkingSlot.objects.all()
    
    for slot in slots:

     # SLOT PRIORITY BEHAVIOR

     slot_probability = {
         1: 90,
         2: 80,
         3: 60,
         4: 40,
         5: 35,
         6: 20
     }

     change_chance = slot_probability.get(
         slot.slot_number,
         50
     )

     if random.randint(1, 100) <= change_chance:

        previous_status = slot.status

        if slot.status == 'available':
            
            occupy_probability = {
                1: 90,
                2: 80,
                3: 60,
                4: 40,
                5: 25,
                6: 10
            }
            
            if random.randint(1, 100) <= occupy_probability.get(slot.slot_number, 50):
                new_status = 'occupied'
            else:
                new_status = 'available'
                
        else:
            
            leave_probability = {
                1: 20,
                2: 25,
                3: 35,
                4: 50,
                5: 70,
                6: 85
            }        
            
            if random.randint(1, 100) <= leave_probability.get(slot.slot_number, 50):
                new_status = 'available'        
            else:
                new_status = 'occupied'    

        slot.status = new_status
        slot.save()

        # VEHICLE ENTERED
        if new_status == 'occupied':

            Vehicle.objects.create(
                vehicle_id=str(uuid.uuid4())[:8],
                slot=slot,
                entry_time=timezone.now(),
                is_occupying=True
            )

        # VEHICLE EXITED
        else:

            latest_log = Vehicle.objects.filter(
                slot=slot,
                is_occupying=True
            ).last()

            if latest_log:

                latest_log.exit_time = timezone.now()
                latest_log.is_occupying = False
                latest_log.save()

    # CALCULATE OCCUPIED SLOTS
    occupied_count = ParkingSlot.objects.filter(
        status='occupied'
    ).count()

# CALCULATE AVAILABLE SLOTS
    available_count = ParkingSlot.objects.filter(
        status='available'
    ).count()

# CURRENT TIME
    now = timezone.now()

# SAVE OCCUPANCY HISTORY
    OccupancyHistory.objects.create(
    occupied_slots=occupied_count,
    available_slots=available_count,
    total_slots=slots.count(),
    day_of_week=now.strftime('%A'),
    hour=now.hour
)

    print(
        f"[{timezone.now().strftime('%H:%M:%S')}] "
        f"Occupied: {occupied_count}"
    )

    # WAIT
    time.sleep(5)