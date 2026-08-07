from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
import requests

class ParkingSlot(models.Model):
    """Model for parking slots"""
    parking_facility = models.ForeignKey('ParkingFacility', on_delete=models.CASCADE, related_name='slots')
    slot_number = models.CharField(max_length=10)
    status = models.CharField(max_length=20, choices=[
        ('available', 'Available'),
        ('occupied', 'Occupied'),
    ], default='available')
    
    sensor_active = models.BooleanField(default=True)
    last_updated = models.DateTimeField(auto_now=True)
    

    def __str__(self):
        return f"Slot {self.parking_facility.name} - {self.slot_number}"

    class Meta:
        ordering = ['slot_number']


class Vehicle(models.Model):
    """Model for vehicles"""
    vehicle_id = models.CharField(max_length=20, unique=True)
    entry_time = models.DateTimeField(default=timezone.now)
    exit_time = models.DateTimeField(null=True, blank=True)
    slot = models.ForeignKey(ParkingSlot, on_delete=models.SET_NULL, null=True, related_name='vehicles')
    is_occupying = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.vehicle_id} - Slot {self.slot.slot_number if self.slot else 'N/A'}"

    class Meta:
        ordering = ['-entry_time']


class OccupancyPrediction(models.Model):
    """Model for occupancy predictions"""
    facility = models.ForeignKey('ParkingFacility', on_delete=models.CASCADE, related_name='predictions',null = True, blank = True)
    day_of_week = models.CharField(max_length=10, choices=[
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ])
    time_slot = models.CharField(max_length=20)
    occupancy_level = models.CharField(max_length=20)
    percentage = models.IntegerField()

    def __str__(self):
        return f"{self.facility.name} - {self.day_of_week} - {self.time_slot}"

    class Meta:
        ordering = ['facility','day_of_week', 'time_slot']


class Alert(models.Model):
    """Model for system alerts"""
    alert_type = models.CharField(max_length=20, choices=[
        ('sensor', 'Sensor Alert'),
        ('occupancy', 'Occupancy Alert'),
    ])
    severity = models.CharField(max_length=20, choices=[
        ('critical', 'Critical'),
        ('warning', 'Warning'),
        ('info', 'Info'),
    ])
    message = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    is_resolved = models.BooleanField(default=False)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.severity.upper()} - {self.message[:50]}"

    class Meta:
        ordering = ['-created_at']


class GateStatus(models.Model):
    """Model for gate status"""
    status = models.CharField(max_length=10, choices=[
        ('open', 'Open'),
        ('closed', 'Closed'),
    ], default='closed')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Gate is {self.status}"

    class Meta:
        verbose_name_plural = "Gate Status"
        
        
class OccupancyHistory(models.Model):
    """Stores historical occupancy data for analytics and ML"""

    timestamp = models.DateTimeField(default=timezone.now)

    occupied_slots = models.IntegerField()
    available_slots = models.IntegerField()

    total_slots = models.IntegerField(default=6)

    day_of_week = models.CharField(max_length=10)
    hour = models.IntegerField()

    def __str__(self):
        return f"{self.timestamp} - {self.occupied_slots} occupied"

    class Meta:
        ordering = ['-timestamp']       
        
class SensorHeartbeat(models.Model):
    sensor_id = models.CharField(max_length=50, unique=True)

    last_seen = models.DateTimeField(auto_now=True)

    status = models.CharField(
        max_length=10,
        choices=[
            ('online', 'Online'),
            ('offline', 'Offline')
        ],
        default='online'
    )

    def __str__(self):
        return f"{self.sensor_id} - {self.status}"
    
class ParkingFacility(models.Model):
    
    manager = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='facilities'
    ) 
    
    sensor_id = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
        null=True
    )

    name = models.CharField(max_length=100)

    owner_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    location = models.CharField(max_length=255)

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    total_slots = models.IntegerField()

    is_approved = models.BooleanField(
        default=False
    )
    
    is_denied = models.BooleanField(default=False)

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    
    def save(self, *args, **kwargs):
        
        if (self.latitude is None or self.longitude is None) and self.location:
            try:
                url = (f"https://nominatim.openstreetmap.org/search?q={self.location}&format=json" f"&limit=1")
                headers = {
                    "User-Agent": "SmartParkingSystem"
                }
                response = requests.get(url, headers=headers)
                data = response.json()
                if data:
                    self.latitude = float(data[0]['lat'])
                    self.longitude = float(data[0]['lon'])
            except Exception:
                pass
        super().save(*args, **kwargs)            

    def __str__(self):
        return self.name    
    
class FacilityApprovalAlert(models.Model):

    facility = models.ForeignKey(
        ParkingFacility,
        on_delete=models.CASCADE
    )

    is_resolved = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Approval Request - {self.facility.name}"    