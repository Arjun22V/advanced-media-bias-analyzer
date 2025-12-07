@echo off
cls
title Complete Setup - Install & Run
color 0B
echo.
echo ============================================================
echo    COMPLETE SETUP: INSTALL PACKAGES AND RUN
echo ============================================================
echo.
echo Step 1: Installing required packages...
echo.
pip install Flask Flask-Cors vaderSentiment
echo.
if errorlevel 1 (
    echo [ERROR] Installation failed!
    echo Please check the error messages above.
    pause
    exit /b 1
)
echo.
echo [SUCCESS] Packages installed!
echo.
echo ============================================================
echo.
echo Step 2: Starting the server...
echo.
echo Server will start in a new window.
echo Keep that window open while using the system!
echo.
pause
start "Media Bias Analyzer - SERVER (Keep this open!)" cmd /k "py -3 media_bias_analyzer.py"
echo.
echo Waiting 5 seconds for server to start...
timeout /t 5 /nobreak >nul
echo.
echo Step 3: Opening web interface...
echo.
start http://127.0.0.1:5000/frontend
echo.
echo ============================================================
echo    SETUP COMPLETE!
echo ============================================================
echo.
echo ✓ Packages installed
echo ✓ Server started (check the new window)
echo ✓ Web interface opened in browser
echo.
echo You can now upload articles and analyze them!
echo.
pause

