from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
import datetime
from rest_framework.test import APIClient
from .models import MeetingRoom, Booking

class BookingAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.room = MeetingRoom.objects.create(name='Room Test', capacity=4)

    def test_create_booking_success(self):
        s = timezone.now() + datetime.timedelta(hours=1)
        e = s + datetime.timedelta(hours=1)
        res = self.client.post(reverse('rooms:book-room', args=[self.room.id]), {
            'start_time': s.isoformat(),
            'end_time': e.isoformat(),
            'title': 'Test'
        }, format='json')
        self.assertEqual(res.status_code, 201)
        self.assertEqual(Booking.objects.count(), 1)

    def test_conflict_booking(self):
        s = timezone.now() + datetime.timedelta(hours=1)
        e = s + datetime.timedelta(hours=1)
        Booking.objects.create(room=self.room, start_time=s, end_time=e)
        s2 = s + datetime.timedelta(minutes=30)
        e2 = e + datetime.timedelta(minutes=30)
        res = self.client.post(reverse('rooms:book-room', args=[self.room.id]), {
            'start_time': s2.isoformat(),
            'end_time': e2.isoformat(),
            'title': 'Overlap'
        }, format='json')
        self.assertEqual(res.status_code, 400)
