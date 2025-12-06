from rest_framework import serializers
from .models import MeetingRoom, Booking
from django.utils import timezone

class MeetingRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeetingRoom
        fields = ['id', 'name', 'capacity', 'location']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'room', 'start_time', 'end_time', 'title', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate(self, data):
        start = data.get('start_time')
        end = data.get('end_time')
        if start is None or end is None:
            raise serializers.ValidationError('start_time and end_time are required')
        if start >= end:
            raise serializers.ValidationError('start_time must be before end_time')
        return data
