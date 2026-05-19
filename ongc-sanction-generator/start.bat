@echo off
echo ============================================================
echo   ONGC Sanction Note Generator
echo ============================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Download Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check API key
if "%ANTHROPIC_API_KEY%"=="" (
    echo WARNING: ANTHROPIC_API_KEY is not set!
    echo.
    set /p ANTHROPIC_API_KEY="Enter your Anthropic API Key: "
    set ANTHROPIC_API_KEY=%ANTHROPIC_API_KEY%
)

echo.
echo Installing dependencies...
pip install -r requirements.txt --quiet
echo.

echo Starting server on http://localhost:8000
echo Press Ctrl+C to stop.
echo.

REM Open browser after 2 seconds
start /b cmd /c "timeout /t 2 >nul && start http://localhost:8000"

python backend\server.py
pause
