@echo off
cls
title Opening Frontend via Server
color 0B
echo.
echo ============================================================
echo          OPENING FRONTEND VIA SERVER
echo ============================================================
echo.
echo This opens the frontend through the server (no CORS issues!)
echo.
echo Make sure the server is running first!
echo If not, run: py -3 media_bias_analyzer.py
echo.
echo Opening: http://127.0.0.1:5000/frontend
echo.
timeout /t 2 /nobreak >nul
start http://127.0.0.1:5000/frontend
echo.
echo Frontend opened in browser!
echo.
echo If you see error, make sure server is running.
echo.
pause

