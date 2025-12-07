@echo off
cls
title Media Bias Analyzer - Starting Server NOW
color 0A
echo.
echo ============================================================
echo          STARTING BACKEND SERVER NOW
echo ============================================================
echo.
echo The server is starting in this window...
echo.
echo Look for this message:
echo    * Running on http://127.0.0.1:5000
echo.
echo IMPORTANT: 
echo   - Keep this window OPEN while using the system
echo   - Don't close this window!
echo   - To stop: Press Ctrl+C
echo.
echo ============================================================
echo.
py -3 media_bias_analyzer.py

