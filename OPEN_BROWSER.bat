@echo off
echo ========================================
echo Opening Media Bias Analyzer in Browser
echo ========================================
echo.
echo Make sure the server is running first!
echo If not, run: py -3 media_bias_analyzer.py
echo.
timeout /t 2 /nobreak >nul
start media_bias_frontend.html
echo.
echo Frontend opened in your default browser!
echo.
echo If the server is not running, you'll see connection errors.
echo Start the server in another terminal first.
echo.
pause

