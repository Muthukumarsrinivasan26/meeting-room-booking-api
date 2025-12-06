'''
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('available/', views.available_rooms_page, name='available_page'),
    path('rooms/<int:room_id>/', views.room_detail_page, name='room_detail_page'),
]
'''
# rooms/urls_frontend.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # List all rooms
    path('available/', views.available_rooms_page, name='available_page'),  # Check available rooms
    path('rooms/<int:room_id>/', views.room_detail_page, name='room_detail_page'),  # Room detail & booking
]
