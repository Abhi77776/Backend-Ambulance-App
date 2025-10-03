# Backend Ambulance App

A Django-based backend for an Ambulance Assistance application. This service exposes APIs for managing hospitals, patients, alerts, and related resources.

## Features
- Django REST backend
- CORS support for frontend integration
- Example models: Hospitals, Patients, Alerts
- Environment-based configuration

## Tech Stack
- Python 3.10+
- Django 4.x
- Django REST Framework

## Project Structure
```
phase2app/
├─ backend/
│  ├─ backend/            # Django project (settings, urls, wsgi)
│  ├─ api/                # App: models, serializers, views, urls
│  └─ manage.py
├─ venv/                  # Local virtual environment (ignored by git)
├─ .gitignore
└─ README.md
```

## Getting Started

### 1) Clone the repository
```bash
git clone <your-repo-url>
cd phase2app
```

### 2) Create and activate a virtual environment (optional but recommended)
Windows (PowerShell):
```powershell
python -m venv venv
./venv/Scripts/Activate.ps1
```

### 3) Install dependencies
If `requirements.txt` exists:
```powershell
pip install -r requirements.txt
```
Otherwise, install manually (minimum):
```powershell
pip install django djangorestframework django-cors-headers
```

### 4) Environment variables
Create a `.env` (or configure environment) with values like:
```
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=replace-me
ALLOWED_HOSTS=*
```
Note: Do not commit secrets. `.env` files are ignored by `.gitignore`.

### 5) Database migrations
```powershell
cd backend
python manage.py migrate
```

### 6) Create a superuser (optional)
```powershell
python manage.py createsuperuser
```

### 7) Run the development server
```powershell
python manage.py runserver
```
Visit: http://127.0.0.1:8000/

## API
- Base URLs are defined in `backend/backend/urls.py` and `backend/api/urls.py`.
- Common endpoints might include:
  - `/api/hospitals/`
  - `/api/patients/`
  - `/api/alerts/`

Open the code in `backend/api/views.py` and `backend/api/serializers.py` for details.

## Development
- Linting, testing, and type checking can be added as needed.
- Static and media directories are ignored by default in `.gitignore`.

## Deployment Notes
- Set `DEBUG=False` and configure `ALLOWED_HOSTS`.
- Use a strong `SECRET_KEY` in the environment.
- Configure a production-ready database (e.g., Postgres) and a WSGI/ASGI server.

## Contributing
Issues and pull requests are welcome. Please open an issue to discuss substantial changes.

## License
Specify your license here (e.g., MIT) if applicable.
