@echo off
REM Pharmacy Management System Startup Script for Windows

echo 🏥 Starting Pharmacy Management System...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    pause
    exit /b 1
)

echo ✅ Prerequisites check completed

REM Setup Backend
echo 🔧 Setting up backend...
cd backend

REM Create virtual environment if it doesn't exist
if not exist "pharmacy_env" (
    echo Creating Python virtual environment...
    python -m venv pharmacy_env
)

REM Activate virtual environment
call pharmacy_env\Scripts\activate.bat

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Copy environment file if it doesn't exist
if not exist ".env" (
    echo Creating environment file...
    copy .env.example .env
    echo ⚠️  Please update .env file with your database credentials
)

echo ✅ Backend setup completed

REM Setup Frontend
echo 🎨 Setting up frontend...
cd ..\frontend

REM Install Node dependencies
echo Installing Node.js dependencies...
npm install

echo ✅ Frontend setup completed

echo.
echo 🎉 Setup completed successfully!
echo.
echo 📖 Next steps:
echo 1. Update backend\.env with your database and other configurations
echo 2. Start the backend server:
echo    cd backend ^&^& python main.py
echo 3. Start the frontend development server (in another terminal):
echo    cd frontend ^&^& npm start
echo 4. Start Celery worker for background tasks (optional):
echo    cd backend ^&^& celery -A app.celery_app worker --loglevel=info
echo.
echo 🌐 Application will be available at:
echo    Frontend: http://localhost:3000
echo    Backend API: http://localhost:8000
echo    API Documentation: http://localhost:8000/docs
echo.
echo 🔐 Default login credentials:
echo    Admin: admin@pharmacy.com / admin123
echo    Pharmacist: pharmacist@pharmacy.com / pharma123
echo.
pause