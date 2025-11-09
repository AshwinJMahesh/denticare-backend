# Database Configuration Status

## Current Status

### ❌ Database Connection: FAILED
- **Error**: PostgreSQL server is not running or not accessible
- **Default Configuration**: 
  - Database: `denticare_db`
  - User: `postgres`
  - Host: `localhost`
  - Port: `5432`

### ✅ Code Issues: FIXED
- Fixed `BookingViewSet` missing queryset attribute
- Fixed `NotificationViewSet` missing queryset attribute
- Added basename parameters to router registration

## Database Setup Options

### Option 1: Use SQLite for Development (EASIEST - Recommended for Quick Start)

SQLite requires no setup and works out of the box. Perfect for development.

**Steps:**
1. Update `backend/denticare_backend/settings.py`:

```python
# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

2. Run migrations:
```powershell
.\venv\Scripts\python.exe manage.py migrate
```

3. Seed data:
```powershell
.\venv\Scripts\python.exe manage.py seed_data
```

4. Start server:
```powershell
.\venv\Scripts\python.exe manage.py runserver
```

### Option 2: Use PostgreSQL (Production-Ready)

#### Step 1: Install PostgreSQL
- Download from: https://www.postgresql.org/download/windows/
- Install and remember your postgres user password

#### Step 2: Create Database and User
Open PowerShell as Administrator and run:

```powershell
# Connect to PostgreSQL (you'll be prompted for password)
psql -U postgres

# In PostgreSQL prompt, run:
CREATE DATABASE denticare_db;
CREATE USER denticare_user WITH PASSWORD 'your_password_here';
GRANT ALL PRIVILEGES ON DATABASE denticare_db TO denticare_user;
\q
```

#### Step 3: Create .env File
Create `backend/.env` file:

```env
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=denticare_db
DB_USER=denticare_user
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=5432

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
CSRF_TRUSTED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

#### Step 4: Run Migrations
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

## Quick Test Commands

### Test Database Connection (PostgreSQL):
```powershell
cd backend
.\venv\Scripts\python.exe -c "import os; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'denticare_backend.settings'); import django; django.setup(); from django.db import connection; connection.ensure_connection(); print('✅ Database connection: SUCCESS')"
```

### Check Django Configuration:
```powershell
.\venv\Scripts\python.exe manage.py check
```

### List Database Settings:
```powershell
.\venv\Scripts\python.exe manage.py diffsettings | findstr DATABASE
```

## Troubleshooting

### PostgreSQL Connection Refused
- **Solution 1**: Start PostgreSQL service:
  ```powershell
  # Check if PostgreSQL service is running
  Get-Service -Name postgresql*
  
  # Start PostgreSQL service (if stopped)
  Start-Service postgresql-x64-14  # Replace with your version
  ```

- **Solution 2**: Use SQLite for development (see Option 1 above)

### Database Doesn't Exist
- Create the database using the PostgreSQL commands above
- Or use SQLite which creates the database automatically

### Migration Errors
- Delete migration files and re-run:
  ```powershell
  python manage.py makemigrations
  python manage.py migrate
  ```

## Recommendation

For **quick development and testing**, use **SQLite** (Option 1). It requires zero setup and works immediately.

For **production deployment**, use **PostgreSQL** (Option 2) for better performance and features.

