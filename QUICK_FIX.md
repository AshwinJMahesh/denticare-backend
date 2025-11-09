# Quick Fix - Django Installation Error

## Problem
The error `ImportError: Couldn't import Django` occurred because Django wasn't installed in the virtual environment.

## Solution Applied
1. ✅ Created/verified virtual environment exists
2. ✅ Upgraded pip to latest version
3. ✅ Updated requirements.txt to use compatible package versions for Python 3.14
4. ✅ Installed all dependencies successfully

## Important Note
Django 5.2.8 was installed (instead of 4.2.7) because Python 3.14 is very new and older package versions don't have pre-built wheels. Django 5.x is compatible and should work fine.

## Next Steps

### 1. Activate Virtual Environment (Always do this first!)
```powershell
cd backend
.\venv\Scripts\Activate.ps1
```

### 2. Set Up Database
Create a `.env` file in the `backend` directory with your database settings:
```env
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=denticare_db
DB_USER=denticare_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
CSRF_TRUSTED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 3. Run Migrations
```powershell
python manage.py makemigrations
python manage.py migrate
```

### 4. Seed Initial Data
```powershell
python manage.py seed_data
```

### 5. Start the Server
```powershell
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## Troubleshooting

### If you get "Module not found" errors:
- Make sure the virtual environment is activated
- You should see `(venv)` in your terminal prompt

### If database connection fails:
- Make sure PostgreSQL is running
- Check your `.env` file has correct database credentials
- Verify the database exists: `psql -U postgres -l`

### If CORS errors occur:
- Make sure `CORS_ALLOWED_ORIGINS` in `.env` includes your React app URL
- Default is `http://localhost:3000`

