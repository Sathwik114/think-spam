@echo off
echo ===================================
echo  ThinkSpam - Quick Start (Windows)
echo ===================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.10+
    pause
    exit /b 1
)

echo [1/5] Python detected
echo.

:: Check virtual environment
if not exist "venv" (
    echo [2/5] Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
) else (
    echo [2/5] Virtual environment exists
)
echo.

:: Activate venv and install
echo [3/5] Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt --quiet
echo Dependencies installed
echo.

:: Check Ollama
echo [4/5] Checking Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Ollama not running. Start with: ollama serve
    echo.
    echo Press any key to continue anyway...
    pause >nul
) else (
    echo Ollama is running
)
echo.

:: Check credentials
if not exist "credentials.json" (
    echo [WARNING] credentials.json not found
    echo Please follow SETUP.md to get Gmail API credentials
    echo.
    echo Press any key to continue anyway...
    pause >nul
)

:: Start app
echo [5/5] Launching ThinkSpam...
echo.
echo ===================================
echo  Opening browser at localhost:8501
echo  Press Ctrl+C to stop
echo ===================================
echo.

streamlit run app.py

pause
