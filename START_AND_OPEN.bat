@echo off
cls
title Media Bias Analyzer - Complete Startup
color 0B
echo.
echo ============================================================
echo          MEDIA BIAS ANALYZER
echo          Fixing Connection Issue...
echo ============================================================
echo.
echo IMPORTANT: The "Failed to fetch" error means the server isn't running!
echo.
echo [Step 1/3] Starting Backend Server...
echo.
start "Media Bias Analyzer - SERVER (Keep this window open!)" cmd /k "py -3 media_bias_analyzer.py"
echo    Server is starting in a separate window...
echo    Look for: "Running on http://127.0.0.1:5000"
echo.
echo [Step 2/3] Waiting for server to be ready (7 seconds)...
timeout /t 7 /nobreak >nul
echo.
echo [Step 3/3] Opening Web Interface...
echo.
echo Opening frontend via server (recommended - avoids browser security issues)...
timeout /t 2 /nobreak >nul
start http://127.0.0.1:5000/frontend
echo.
echo Alternative: You can also open media_bias_frontend.html directly
echo.
echo ============================================================
echo          READY TO USE!
echo ============================================================
echo.
echo ✓ Backend Server: Running in separate window (KEEP IT OPEN!)
echo ✓ Web Interface: Opened in your browser
echo.
echo IMPORTANT:
echo   - Keep the server window open while using the system
echo   - If you close the server window, you'll get "Failed to fetch" again
echo   - To stop: Close the server window or press Ctrl+C in that window
echo.
echo Now try uploading your articles - it should work!
echo.
pause

