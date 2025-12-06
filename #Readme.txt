# Meeting Room Booking System – Setup Guide

## Prerequisites
- Python 3.10 or above
- pip installed
- Virtual environment module installed
- Django & Django REST Framework installed

---

## Step 1: Extract the Project
- Unzip the project folder.
- Open it in **VS Code**, **PyCharm**, or any editor.

---

## Step 2: Create a Virtual Environment
In the project folder, run:

python -m venv venv

Activate it:

### For Windows:
venv\Scripts\activate

### For macOS/Linux:
source venv/bin/activate

---

## Step 3: Install Required Python Packages
pip install -r requirements.txt

---

## Step 4: Apply Database Migrations
python manage.py migrate

---

## Step 5: (Optional) Create Admin User
python manage.py createsuperuser

---

## Step 6: Run the Server
python manage.py runserver

---

## Step 7: Open in Browser

### User Interface:
Home page:  
http://127.0.0.1:8000/rooms/

Available rooms:  
http://127.0.0.1:8000/available/

Room detail + booking page:  
http://127.0.0.1:8000/rooms/<room_id>/

### Admin Page:
http://127.0.0.1:8000/admin/

### API Endpoints:
List Rooms:  
http://127.0.0.1:8000/api/v1/meeting-rooms/

Book Room:  
http://127.0.0.1:8000/api/v1/meeting-rooms/<room_id>/book/

List all bookings:  
http://127.0.0.1:8000/api/v1/bookings/

---

## Stopping the Server
Press CTRL + C in the terminal.

---

## Deactivate Virtual Environment
deactivate

---

This README contains all steps required to run the Django Meeting Room Booking System.
