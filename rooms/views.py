from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response

from django.shortcuts import get_object_or_404, render
from django.db import transaction
from django.utils.dateparse import parse_datetime
from django.views.decorators.csrf import ensure_csrf_cookie

from .models import MeetingRoom, Booking
from .serializers import MeetingRoomSerializer, BookingSerializer

from django.shortcuts import render, get_object_or_404
from .models import MeetingRoom


# 1. List all rooms
class MeetingRoomListAPIView(generics.ListAPIView):
    queryset = MeetingRoom.objects.all()
    serializer_class = MeetingRoomSerializer


# 2. Room details by ID
class MeetingRoomRetrieveAPIView(generics.RetrieveAPIView):
    queryset = MeetingRoom.objects.all()
    serializer_class = MeetingRoomSerializer


# 3. List all bookings
class BookingListAPIView(generics.ListAPIView):
    queryset = Booking.objects.select_related('room').all()
    serializer_class = BookingSerializer


# 4. Book a room
class BookRoomAPIView(APIView):
    def post(self, request, room_id):
        room = get_object_or_404(MeetingRoom, id=room_id)
        serializer = BookingSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        start = serializer.validated_data['start_time']
        end = serializer.validated_data['end_time']

        # Prevent double-booking
        with transaction.atomic():
            conflict = Booking.objects.select_for_update().filter(
                room=room,
                start_time__lt=end,
                end_time__gt=start
            )
            if conflict.exists():
                return Response({"detail": "Room unavailable for the requested time range."},
                                status=status.HTTP_400_BAD_REQUEST)

            booking = Booking.objects.create(
                room=room,
                start_time=start,
                end_time=end,
                title=serializer.validated_data.get('title', '')
            )

        return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)


# 5. Available rooms filter API
class AvailableRoomsListAPIView(generics.ListAPIView):
    serializer_class = MeetingRoomSerializer

    def get_queryset(self):
        qs = MeetingRoom.objects.all()
        start_time = self.request.query_params.get("start_time")
        end_time = self.request.query_params.get("end_time")

        if start_time and end_time:
            s = parse_datetime(start_time)
            e = parse_datetime(end_time)
            if s is None or e is None:
                return MeetingRoom.objects.none()

            overlapping = Booking.objects.filter(
                start_time__lt=e,
                end_time__gt=s
            ).values_list("room_id", flat=True)

            return qs.exclude(id__in=overlapping)

        return qs



def index(request):
    rooms = MeetingRoom.objects.all()
    return render(request, "rooms/index.html", {"rooms": rooms})

def available_rooms_page(request):
    rooms = MeetingRoom.objects.filter(is_available=True)
    return render(request, "rooms/available_rooms.html", {"rooms": rooms})

def room_detail_page(request, room_id):
    room = get_object_or_404(MeetingRoom, id=room_id)
    return render(request, "rooms/room_detail.html", {"room": room})

