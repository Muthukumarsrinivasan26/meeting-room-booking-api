'''
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from .views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/v1/meeting-rooms/', include('rooms.urls')),
]
'''
'''
from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/v1/meeting-rooms/', include('rooms.urls')),
]
'''
'''
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('rooms.urls')),  # Home page & UI
    path('admin/', admin.site.urls),   # Admin panel
]
'''
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('rooms/', include('rooms.urls')),  # <-- This prefix is required
]

