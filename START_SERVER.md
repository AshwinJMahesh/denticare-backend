# How to Start the Django Server

## Quick Start

### Step 1: Open Terminal in VS Code
- Press `` Ctrl + ` `` (backtick) to open terminal
- Or go to: Terminal → New Terminal

### Step 2: Navigate to Backend Directory
```powershell
cd backend
```

### Step 3: Start the Server
```powershell
.\venv\Scripts\python.exe manage.py runserver
```

### Step 4: Keep the Server Running
- **DO NOT** press Ctrl+C while developing
- Leave the terminal window open
- The server will automatically reload when you make code changes
- You should see: `Starting development server at http://127.0.0.1:8000/`

### Step 5: Test the Server
Open a new terminal (keep the server running in the first one) and test:
```powershell
# Test clinics endpoint
curl http://localhost:8000/api/clinics/
```

Or open in browser: http://localhost:8000/api/clinics/

## Common Issues

### Issue: "KeyboardInterrupt" messages
- **Cause**: You pressed Ctrl+C, which stops the server
- **Solution**: This is normal! Just restart the server using Step 3 above
- **Tip**: Don't stop the server while developing - leave it running

### Issue: "Port already in use"
- **Cause**: Another process is using port 8000
- **Solution**: 
  ```powershell
  # Option 1: Use a different port
  .\venv\Scripts\python.exe manage.py runserver 8001
  
  # Option 2: Find and kill the process using port 8000
  netstat -ano | findstr :8000
  taskkill /PID <PID_NUMBER> /F
  ```

### Issue: "ModuleNotFoundError"
- **Cause**: Virtual environment not activated
- **Solution**: Make sure you're using the venv Python:
  ```powershell
  .\venv\Scripts\python.exe manage.py runserver
  ```

### Issue: "Database locked"
- **Cause**: Another process is using the SQLite database
- **Solution**: Close other Django processes or restart your computer

## Server Status

When the server is running correctly, you should see:
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
November 09, 2025 - 01:48:00
Django version 5.2.8, using settings 'denticare_backend.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

## Development Workflow

1. **Start Server**: Run `.\venv\Scripts\python.exe manage.py runserver`
2. **Keep Running**: Leave the terminal open with the server running
3. **Make Changes**: Edit your code files
4. **Auto Reload**: Django will automatically reload when you save changes
5. **Test API**: Use browser or Postman to test endpoints
6. **Stop Server**: Only press Ctrl+C when you're done for the day

## API Endpoints

Once the server is running, these endpoints are available:

- **Clinics**: http://localhost:8000/api/clinics/
- **Register**: http://localhost:8000/api/auth/register/
- **Login**: http://localhost:8000/api/auth/login/
- **Current User**: http://localhost:8000/api/auth/me/ (requires auth)
- **Bookings**: http://localhost:8000/api/bookings/ (requires auth)
- **Notifications**: http://localhost:8000/api/notifications/ (requires auth)

## Testing with Demo User

**Username**: `patient`  
**Password**: `demo`

Test login:
```powershell
curl -X POST http://localhost:8000/api/auth/login/ `
  -H "Content-Type: application/json" `
  -d '{\"username\":\"patient\",\"password\":\"demo\",\"role\":\"patient\"}'
```

