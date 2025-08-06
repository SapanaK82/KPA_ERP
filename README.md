# KPA-ERP Backend (Django REST Framework)

This is the backend for the KPA-ERP-FE system, built with Django and Django REST Framework. It provides APIs for submitting and managing Wheel Specification Forms.

##  Tech Stack

- Python 3.13.0
- Django 5.2.4
- Django REST Framework 3.16.0
- PostgreSQL 17
- Postman 11.39.5

##  Project Structure

backend/
├── app1/ # App for wheel specifications
│ ├── models.py
│ ├── serializers.py
│ ├── views.py
│ └── urls.py
├── backend/
│ └── settings.py
│ └── urls.py
├── manage.py
└── requirements.txt

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate

# Apply migrations
python manage.py migrate

# Run server
python manage.py runserver

# Clone the repository for frontend
git clone https://github.com/s2pl/KPA-ERP-FE.git
cd KPA-ERP-FE


# API end points
# 1. Create Form
URL: POST /api/app1/wheel-specifications-create/
Sample Request Body (JSON):

{
  "formNumber": "WHEEL-2025-006",
  "submittedBy": "user_id_123",
  "submittedDate": "2025-07-03",
  "fields": {
    "treadDiameterNew": "915 (900-1000)",
    "lastShopIssueSize": "837 (800-900)",
    "condemningDia": "825 (800-900)",
    "wheelGauge": "1600 (+2,-1)"
  }
}
# Response

{
  "success": true,
  "message": "Wheel specification created successfully",
  "data": { ... }
}

# 2. List All Forms
URL: GET /api/app1/wheel-specifications-list/

# Response:

{
  "success": true,
  "message": "All wheel specification forms fetched successfully.",
  "data": [ ... ]
}

3. Filter Forms 

URL: GET /api/app1/wheel-specifications-list/?formNumber=WHEEL-2025-006&submittedBy=user_id_123

This fetches forms matching any of the provided filters using an OR condition.

# Response:

{
  "success": true,
  "message": "Filtered wheel specification forms fetched successfully.",
  "data": [ displays single form ]
}

# postman collection public link

https://sapanakautikwar-9679093.postman.co/workspace/sapanakautikwar's-Workspace~69143365-1f67-47a4-8f87-9b726a8649c2/collection/47334868-32db6378-0dd9-48e0-8440-37c5008ef218?action=share&creator=47334868

