@echo off
cls
title Media Bias Analyzer - Quick Start Commands
color 0A
echo.
echo ============================================================
echo    MEDIA BIAS ANALYZER - QUICK START
echo ============================================================
echo.
echo This script will help you run the commands step by step.
echo.
echo ============================================================
echo.
echo STEP 1: Checking Python Installation...
echo.
py -3 --version 2>nul
if errorlevel 1 (
    echo [ERROR] Python not found! Trying alternatives...
    python --version 2>nul
    if errorlevel 1 (
        echo [ERROR] Python is not installed or not in PATH.
        echo Please install Python 3.8+ from python.org
        pause
        exit
    ) else (
        set PYTHON_CMD=python
    )
) else (
    set PYTHON_CMD=py -3
    echo [OK] Python found!
)
echo.
echo ============================================================
echo.
echo STEP 2: Navigating to project folder...
echo.
cd /d "%~dp0"
echo Current directory: %CD%
echo.
echo ============================================================
echo.
echo STEP 3: Checking for required packages...
echo.
echo Checking Flask...
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Flask not found. Installing required packages...
    echo.
    pip install Flask Flask-Cors vaderSentiment
    if errorlevel 1 (
        echo [ERROR] Failed to install packages!
        echo Please run manually: pip install Flask Flask-Cors vaderSentiment
        pause
        exit
    )
) else (
    echo [OK] Required packages are installed!
)
echo.
echo ============================================================
echo.
echo STEP 4: Starting the server...
echo.
echo Server will start in a new window.
echo.
echo IMPORTANT: Keep that window open while using the system!
echo.
pause
echo.
start "Media Bias Analyzer - SERVER (Keep this open!)" cmd /k "%PYTHON_CMD% media_bias_analyzer.py"
echo.
echo Waiting 5 seconds for server to start...
timeout /t 5 /nobreak >nul
echo.
echo ============================================================
echo.
echo STEP 5: Opening web interface...
echo.
start media_bias_frontend.html
echo.
echo ============================================================
echo.
echo ✅ SETUP COMPLETE!
echo.
echo Backend Server: Running in separate window
echo Web Interface: Opened in your browser
echo.
echo You can now upload articles and analyze them!
echo.
echo ============================================================
echo.
pause

