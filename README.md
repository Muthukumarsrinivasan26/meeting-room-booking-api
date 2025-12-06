# Meeting Room Booking

A Django + DRF project with a Bootstrap frontend for booking meeting rooms.

## Setup

1. Create a virtual environment and install requirements:
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

2. Apply migrations:
   python manage.py makemigrations
   python manage.py migrate

3. Create superuser (optional):
   python manage.py createsuperuser

4. Run server:
   python manage.py runserver

Visit http://127.0.0.1:8000/ for frontend pages and /api/v1/ for APIs.
