# Quick Start Guide - Django Backend

## Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip

## Quick Setup

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create PostgreSQL Database
```sql
CREATE DATABASE denticare_db;
```

### 4. Configure Environment
```bash
# Copy .env.example to .env and edit with your database credentials
cp .env.example .env
```

Edit `.env`:
```
DB_NAME=denticare_db
DB_USER=postgres
DB_PASSWORD=your_password
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Seed Initial Data
```bash
python manage.py seed_data
```

### 7. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 8. Run Server
```bash
python manage.py runserver
```

API will be available at: `http://localhost:8000/api/`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register
- `POST /api/auth/login/` - Login
- `POST /api/auth/logout/` - Logout
- `GET /api/auth/me/` - Current user

### Clinics
- `GET /api/clinics/` - List clinics
- `POST /api/clinics/` - Create clinic

### Bookings
- `GET /api/bookings/` - List bookings
- `POST /api/bookings/` - Create booking
- `PUT /api/bookings/{id}/` - Update booking (status)

### Notifications
- `GET /api/notifications/` - List notifications

## Testing with curl

### Register
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test123","password_confirm":"test123","first_name":"Test","last_name":"User","email":"test@example.com","role":"patient"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test123"}'
```

### Get Clinics
```bash
curl http://localhost:8000/api/clinics/
```

## Next Steps

1. Update React frontend to use API endpoints
2. Configure CORS for production
3. Set up authentication token storage
4. Update all API calls in frontend

For detailed documentation, see `README.md` and `BACKEND_SETUP.md`.








