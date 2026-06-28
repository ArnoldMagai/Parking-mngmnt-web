from rest_framework import serializers
from .models import ParkingFacility


class ParkingFacilitySerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = ParkingFacility

        fields = [
            'id',
            'name',
            'owner_name',
            'location',
            'email',
            'phone',
            'total_slots',
            'latitude',
            'longitude',
            'is_approved'
        ]