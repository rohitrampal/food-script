@echo off
REM Setup script for Food Data Aggregation Application (Windows)

echo 🍽️  Food Data Aggregation - Setup Script
echo ==========================================
echo.

REM Check Python
echo Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)
python --version
echo ✅ Python found

REM Setup Backend
echo.
echo 📦 Setting up backend...
cd backend

REM Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Initialize database
echo Initializing database...
python scripts\collect_data.py

echo.
echo ✅ Backend setup complete!
echo.
echo To start the backend server, run:
echo   cd backend
echo   venv\Scripts\activate
echo   python run.py
echo.

cd ..

REM Frontend instructions
echo 📱 Frontend Setup
echo =================
echo.
echo To serve the frontend, run one of these commands from the frontend directory:
echo   python -m http.server 8080
echo   OR
echo   npx http-server -p 8080
echo.
echo Then open http://localhost:8080 in your browser
echo.

pause
