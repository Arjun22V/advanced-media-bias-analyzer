@echo off
cls
title Media Bias Analyzer
color 0B
echo.
echo ============================================================
echo          MEDIA BIAS ANALYZER
echo          Starting Complete System...
echo ============================================================
echo.
echo [1/3] Starting Backend Server...
start "Media Bias Analyzer - Backend Server" cmd /k "py -3 media_bias_analyzer.py"
echo    Server starting on http://127.0.0.1:5000
echo.
echo [2/3] Waiting for server to initialize...
timeout /t 4 /nobreak >nul
echo.
echo [3/3] Opening Web Interface in Browser...
start media_bias_frontend.html
echo.
echo ============================================================
echo          SYSTEM READY!
echo ============================================================
echo.
echo ✓ Backend Server: Running (see separate window)
echo ✓ Web Interface: Opened in your browser
echo.
echo You can now upload articles and analyze them!
echo.
echo To stop: Close the server window or press Ctrl+C in that window
echo.
pause

