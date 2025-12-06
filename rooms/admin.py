from django.contrib import admin
from .models import MeetingRoom, Booking

@admin.register(MeetingRoom)
class MeetingRoomAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'capacity', 'location')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'room', 'title', 'start_time', 'end_time', 'created_at')
    list_filter = ('room',)
