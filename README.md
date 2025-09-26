# Django Healthcare Backend

A complete Django + DRF backend for a simple healthcare system with JWT authentication,
Patients, Doctors, and Patient-Doctor mappings.

## What's included
- Django project: `healthcare_proj`
- Django app: `core`
- PostgreSQL-ready settings using environment variables (`python-decouple`)
- JWT auth using `djangorestframework-simplejwt`
- Models, serializers, viewsets, permissions, and admin registration
- Example `.env.example`, `requirements.txt`, and `README.md`
- Postman-ready endpoints documented in README

## Setup (local)
1. Create virtualenv:
```bash
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and set values.

3. Create PostgreSQL database and user as per `.env`.

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API endpoints (summary)
- POST /api/auth/register/        -> register
- POST /api/auth/login/           -> obtain JWT (access & refresh)
- POST /api/auth/refresh/         -> refresh JWT
- /api/patients/                  -> patients (auth required to write)
- /api/doctors/                   -> doctors
- /api/mappings/                  -> patient-doctor mappings

See `healthcare_proj/urls.py` and `core/views.py` for details.

