from django.contrib import admin
from .models import ParkingSlot, Vehicle, OccupancyPrediction, Alert, GateStatus, SensorHeartbeat, ParkingFacility


@admin.register(ParkingSlot)
class ParkingSlotAdmin(admin.ModelAdmin):
    list_display = ['slot_number', 'status']
    list_filter = ['status']
    search_fields = ['slot_number']
    

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['vehicle_id', 'slot', 'entry_time', 'exit_time', 'is_occupying']
    list_filter = ['is_occupying', 'entry_time']
    search_fields = ['vehicle_id']
    date_hierarchy = 'entry_time'


@admin.register(OccupancyPrediction)
class OccupancyPredictionAdmin(admin.ModelAdmin):
    list_display = ['day_of_week', 'time_slot', 'occupancy_level', 'percentage']
    list_filter = ['day_of_week', 'occupancy_level']


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['alert_type', 'severity', 'message', 'created_at', 'is_resolved']
    list_filter = ['alert_type', 'severity', 'is_resolved']
    search_fields = ['message']
    date_hierarchy = 'created_at'


@admin.register(GateStatus)
class GateStatusAdmin(admin.ModelAdmin):
    list_display = ['status', 'updated_at']
    
    
@admin.register(SensorHeartbeat)
class SensorHeartbeatAdmin(admin.ModelAdmin):
    list_display = ['sensor_id', 'status', 'last_seen']
    list_filter = ['status']
    search_fields = ['sensor_id']
    date_hierarchy = 'last_seen'

@admin.register(ParkingFacility)
class ParkingFacilityAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner_name', 'location', 'is_approved',]
    list_filter = ['is_approved',]
    search_fields = ['name', 'location',]