@echo off
REM Quick start script - uses refactored backend (main_v2.py) by default
REM For interactive mode, use start.bat instead

echo ========================================
echo 🚀 NEXUS Quick Start
echo ========================================
echo.

REM Start Ollama if not running
tasklist /FI "IMAGENAME eq ollama.exe" 2>NUL | find /I /N "ollama.exe">NUL
if "%ERRORLEVEL%"=="1" (
    echo Starting Ollama...
    start /B ollama serve
    timeout /t 5 /nobreak >nul
)

REM Start backend (refactored version)
echo Starting backend...
cd backend
start "NEXUS Backend" cmd /k "conda activate mail && python main_v2.py"
cd ..
timeout /t 5 /nobreak >nul

REM Start frontend
echo Starting frontend...
cd frontend
start "NEXUS Frontend" cmd /k "npm run dev"
cd ..

echo.
echo ✅ NEXUS is running!
echo 🌐 http://localhost:3000
echo.
pause
