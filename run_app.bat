@echo off
echo ====================================================
echo      SCIENCE FEED - PARALLEL API BACKEND
echo ====================================================
echo.

REM Get the local IP address
echo [1/7] Detecting network configuration...
for /f "tokens=2 delims=:" %%i in ('ipconfig ^| findstr /i "IPv4"') do (
    set "ip=%%i"
    set "ip=!ip: =!"
    if not "!ip!"=="" (
        echo Found IP: !ip!
        goto :found_ip
    )
)
:found_ip

REM Set SSL and environment variables
echo [2/7] Configuring SSL and environment...
set PYTHONHTTPSVERIFY=0
set REQUESTS_CA_BUNDLE=
set CURL_CA_BUNDLE=
set SSL_VERIFY=false
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

REM Check Python installation
echo [3/7] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
) else (
    python --version
)

REM Check required packages
echo [4/7] Checking required packages...
python -c "import flask, flask_cors, requests, concurrent.futures" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing required packages...
    pip install flask flask-cors requests
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install packages
        pause
        exit /b 1
    )
) else (
    echo All packages are installed
)

REM Check port availability
echo [5/7] Checking port availability...
netstat -an | findstr ":5000 " >nul
if %errorlevel% equ 0 (
    echo WARNING: Port 5000 is already in use
    echo Attempting to stop existing processes...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":5000 "') do (
        taskkill /PID %%a /F >nul 2>&1
    )
    timeout /t 2 >nul
)

REM Test internet connectivity
echo [6/7] Testing internet connectivity...
ping -n 1 8.8.8.8 >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: No internet connection detected
    echo APIs may not work, but server will still start
) else (
    echo Internet connection: OK
)

echo [7/7] Starting parallel API backend...
echo.
echo ====================================================
echo 🔬 SCIENCE FEED - PARALLEL API BACKEND
echo ====================================================
echo.
echo Features:
echo   ⚡ Calls 5 APIs simultaneously (parallel processing)
echo   🌍 Real papers from arXiv, PubMed, Crossref, etc.
echo   ⏱️  Response time: 10-15s first request, ^<1s cached
echo   🔄 Smart caching system
echo   📱 React Native ready
echo.
echo Server URLs:
for /f "tokens=2 delims=:" %%i in ('ipconfig ^| findstr /i "IPv4"') do (
    set "ip=%%i"
    set "ip=!ip: =!"
    if not "!ip!"=="" (
        echo   📋 Test: http://!ip!:5000/test
        echo   📊 Papers: http://!ip!:5000/api/papers
        echo   🏥 Health: http://!ip!:5000/health
    )
)
echo.
echo 📱 React Native Configuration:
echo   Update your app to use: !ip!:5000
echo.
echo ⚡ Expected Performance:
echo   First request: 10-15 seconds (fetching from APIs)
echo   Cached requests: ^<1 second
echo   Papers per request: 10-15 from multiple sources
echo.
echo Press Ctrl+C to stop the server
echo ====================================================
echo.

REM Start the parallel backend
python app.py
if %errorlevel% neq 0 (
    echo.
    echo ❌ ERROR: Parallel backend failed to start
    echo.
    echo Troubleshooting steps:
    echo 1. Make sure app.py is in the current directory
    echo 2. Check if all Python packages are installed
    echo 3. Verify port 5000 is not in use by another application
    echo 4. Try running as administrator
    echo 5. Check Windows Firewall settings
    echo.
    echo Common solutions:
    echo - pip install flask flask-cors requests
    echo - netstat -ano ^| findstr :5000  (check what's using port)
    echo - Right-click Command Prompt ^> Run as administrator
    echo.
)

echo.
echo Server stopped. Press any key to exit...
pause >nul