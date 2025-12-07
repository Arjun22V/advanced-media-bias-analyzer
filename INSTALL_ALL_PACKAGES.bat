@echo off
cls
title Installing All Required Packages
color 0B
echo.
echo ============================================================
echo    INSTALLING ALL REQUIRED PACKAGES
echo ============================================================
echo.
echo This will install all packages from requirements.txt
echo This may take several minutes...
echo.
echo ============================================================
echo.
pip install -r requirements.txt
echo.
echo ============================================================
echo.
if errorlevel 1 (
    echo [ERROR] Some packages failed to install!
    echo You may need to install them manually.
    echo Try: pip install Flask Flask-Cors vaderSentiment
    pause
    exit /b 1
) else (
    echo [SUCCESS] All packages installed!
    echo.
    echo Now you can start the server:
    echo   py -3 media_bias_analyzer.py
)
echo.
pause

