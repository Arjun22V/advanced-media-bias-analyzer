@echo off
cls
title Installing Required Packages
color 0A
echo.
echo ============================================================
echo    INSTALLING REQUIRED PACKAGES
echo ============================================================
echo.
echo This will install Flask, Flask-Cors, and vaderSentiment
echo Please wait, this may take a few minutes...
echo.
echo ============================================================
echo.
pip install Flask Flask-Cors vaderSentiment
echo.
echo ============================================================
echo.
if errorlevel 1 (
    echo [ERROR] Installation failed!
    echo Try running: pip install Flask Flask-Cors vaderSentiment
    pause
    exit /b 1
) else (
    echo [SUCCESS] Packages installed successfully!
    echo.
    echo Now you can run: py -3 media_bias_analyzer.py
)
echo.
pause

