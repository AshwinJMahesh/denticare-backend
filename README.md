<<<<<<< HEAD
# Denticare Django Backend

Django REST API backend with PostgreSQL database for the Denticare dental clinic booking portal.

## Prerequisites

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

## Setup Instructions

### 1. Install PostgreSQL

Make sure PostgreSQL is installed and running on your system.

### 2. Create Virtual Environment

```bash
cd backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database

Create a PostgreSQL database:

```sql
CREATE DATABASE denticare_db;
CREATE USER postgres WITH PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE denticare_db TO postgres;
```

### 5. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` file with your database credentials:

```
DB_NAME=denticare_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 6. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 8. Load Initial Data (Optional)

Create default clinics:

```bash
python manage.py shell
```

Then in the shell:

```python
from api.models import Clinic
clinics = ['Downtown Dental', 'Riverside Smiles', 'Hillside Family Dental']
for name in clinics:
    Clinic.objects.get_or_create(name=name)
```

### 9. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/logout/` - Logout user
- `GET /api/auth/me/` - Get current user

### Clinics
- `GET /api/clinics/` - List all clinics
- `POST /api/clinics/` - Create clinic (authenticated)
- `GET /api/clinics/{id}/` - Get clinic details
- `PUT /api/clinics/{id}/` - Update clinic (authenticated)
- `DELETE /api/clinics/{id}/` - Delete clinic (authenticated)

### Bookings
- `GET /api/bookings/` - List bookings (filtered by user role)
- `POST /api/bookings/` - Create booking
- `GET /api/bookings/{id}/` - Get booking details
- `PUT /api/bookings/{id}/` - Update booking
- `DELETE /api/bookings/{id}/` - Delete booking
- `POST /api/bookings/{id}/update_status/` - Update booking status (staff only)

### Notifications
- `GET /api/notifications/` - List user notifications
- `GET /api/notifications/{id}/` - Get notification details

### Staff Audit
- `GET /api/staff-audit/` - List staff audit log (admin only)

## API Authentication

The API uses Token Authentication. Include the token in the Authorization header:

```
Authorization: Token your_token_here
```

## Testing the API

You can test the API using curl or a tool like Postman:

### Register a user:
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "patient1",
    "password": "password123",
    "password_confirm": "password123",
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "role": "patient"
  }'
```

### Login:
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "patient1",
    "password": "password123"
  }'
```

### Get clinics:
```bash
curl http://localhost:8000/api/clinics/
```

## Database Models

- **User**: Custom user model with roles (patient, staff, admin)
- **Clinic**: Dental clinics
- **Booking**: Patient bookings/consultations
- **Notification**: User notifications
- **StaffAudit**: Staff account audit log

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in `.env`
2. Set a strong `SECRET_KEY`
3. Configure proper `ALLOWED_HOSTS`
4. Use a production-ready database
5. Set up proper CORS origins
6. Use a production WSGI server (e.g., Gunicorn)
7. Set up static file serving
8. Use environment variables for all secrets



=======
# denticare-backend
>>>>>>> c6f16cb718fc040310f439e25aace51173f20072
