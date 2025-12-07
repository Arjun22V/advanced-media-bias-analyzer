@echo off
title Media Bias Analyzer - Complete Setup
color 0A
echo.
echo ============================================================
echo    MEDIA BIAS ANALYZER - COMPLETE SETUP
echo ============================================================
echo.
echo Step 1: Starting Backend Server...
echo.

start "Media Bias Analyzer Server" cmd /k "py -3 media_bias_analyzer.py"

echo Waiting for server to start (5 seconds)...
timeout /t 5 /nobreak >nul

echo.
echo Step 2: Opening Frontend in Browser...
echo.

start media_bias_frontend.html

echo.
echo ============================================================
echo    SETUP COMPLETE!
echo ============================================================
echo.
echo Backend Server: Running in separate window
echo Frontend: Opened in your default browser
echo.
echo The server is running at: http://127.0.0.1:5000
echo.
echo You can now:
echo   - Upload articles (PDF, DOCX, TXT, HTML)
echo   - Upload images for analysis
echo   - Click "Analyze Media Bias" to get results
echo.
echo To stop the server, close the server window or press Ctrl+C
echo.
pause

