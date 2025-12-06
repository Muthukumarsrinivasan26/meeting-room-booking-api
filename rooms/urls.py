'''
from django.urls import path
from . import views

app_name = 'rooms'

urlpatterns = [
    # ---------- API URLs ----------
    path('api/v1/meeting-rooms/', views.MeetingRoomListAPIView.as_view(), name='api-room-list'),
    path('api/v1/meeting-rooms/<int:pk>/', views.MeetingRoomRetrieveAPIView.as_view(), name='api-room-detail'),
    path('api/v1/meeting-rooms/<int:room_id>/book/', views.BookRoomAPIView.as_view(), name='api-book-room'),
    path('api/v1/meeting-rooms/available/', views.AvailableRoomsListAPIView.as_view(), name='api-available-rooms'),
    path('api/v1/bookings/', views.BookingListAPIView.as_view(), name='api-booking-list'),

    # ---------- UI URLs ----------
    path('', views.index, name='index'),
    path('available/', views.available_rooms_page, name='available-rooms-page'),
    #path('room/<int:room_id>/', views.room_detail_page, name='room-detail-page'),
    path('<int:room_id>/', views.room_detail_page, name='room-detail-page'),
]
'''
from django.urls import path
from . import views

app_name = 'rooms'

urlpatterns = [
    # ---------- API URLs ----------
    path('api/v1/meeting-rooms/', views.MeetingRoomListAPIView.as_view(), name='api-room-list'),
    path('api/v1/meeting-rooms/<int:pk>/', views.MeetingRoomRetrieveAPIView.as_view(), name='api-room-detail'),
    path('api/v1/meeting-rooms/<int:room_id>/book/', views.BookRoomAPIView.as_view(), name='api-book-room'),
    path('api/v1/meeting-rooms/available/', views.AvailableRoomsListAPIView.as_view(), name='api-available-rooms'),
    path('api/v1/bookings/', views.BookingListAPIView.as_view(), name='api-booking-list'),

    # ---------- USER INTERFACE URLs ----------
    path('', views.index, name='index'),  # /rooms/
    path('available/', views.available_rooms_page, name='available-rooms-page'),  # /rooms/available/
    path('<int:room_id>/', views.room_detail_page, name='room-detail-page'),  # /rooms/3/
]
