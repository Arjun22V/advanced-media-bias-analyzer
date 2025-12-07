# Fixing "Failed to fetch" Error

## Problem
You're seeing "Analysis failed: Failed to fetch" when trying to analyze articles.

## Cause
The backend server is not running. The frontend (browser) is trying to connect to the server at `http://127.0.0.1:5000`, but it's not available.

## Solution

### Step 1: Start the Backend Server

Open a new terminal/command prompt window and run:

```cmd
py -3 media_bias_analyzer.py
```

**OR** double-click: `START_SERVER.bat`

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 2: Verify Server is Running

Open your browser and go to:
```
http://127.0.0.1:5000/health
```

You should see a JSON response with server status. If you see an error, the server isn't running properly.

### Step 3: Use the Frontend

Once the server is running:
1. Open `media_bias_frontend.html` in your browser
2. Upload your articles
3. Click "Analyze Media Bias"
4. It should work now!

## Quick Fix Script

I've created a batch file that does everything:

**Double-click: `RUN_COMPLETE.bat`**

This will:
1. Start the backend server in a separate window
2. Wait a few seconds for it to start
3. Open the frontend in your browser

## Common Issues

### Issue 1: Port 5000 Already in Use
**Solution:** 
- Close other applications using port 5000
- Or change the port in `media_bias_analyzer.py` (line 824) to a different port like 5001

### Issue 2: Python Not Found
**Solution:**
- Make sure Python is installed
- Try using `python` instead of `py -3`
- Or use `python3` on Linux/Mac

### Issue 3: Dependencies Missing
**Solution:**
```cmd
pip install Flask Flask-Cors vaderSentiment
```

### Issue 4: Still Getting Errors
**Solution:**
1. Check the server window for error messages
2. Make sure no firewall is blocking port 5000
3. Try accessing http://127.0.0.1:5000/ directly in browser

## Testing the Connection

Run this in PowerShell to test:
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:5000/health" -UseBasicParsing
```

If this works, the server is running. If not, start the server first.

## Summary

**Always make sure the backend server is running before using the frontend!**

The server must be running in a terminal window while you use the web interface.

