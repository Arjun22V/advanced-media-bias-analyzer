# Troubleshooting "Failed to fetch" Error

## ❌ The Problem
When you click "Analyze Media Bias", you see:
```
Analysis failed: Failed to fetch
```

## ✅ The Solution

### The backend server MUST be running!

The frontend (web page) needs to connect to the backend server. If the server isn't running, you'll get this error.

## Step-by-Step Fix

### Option 1: Quick Fix (Recommended)
1. **Double-click**: `START_AND_OPEN.bat`
   - This starts the server automatically
   - Opens the web interface
   - Everything is ready!

### Option 2: Manual Fix

**Step 1:** Open a command prompt/terminal

**Step 2:** Navigate to your project folder:
```cmd
cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"
```

**Step 3:** Start the server:
```cmd
py -3 media_bias_analyzer.py
```

**Step 4:** You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**Step 5:** Keep that window open and use the web interface

**Step 6:** Open `media_bias_frontend.html` in your browser and try again

## How to Verify Server is Running

### Method 1: Check the Server Window
- Look for a terminal window showing "Running on http://127.0.0.1:5000"
- If you don't see this, the server isn't running!

### Method 2: Test in Browser
Open this URL in your browser:
```
http://127.0.0.1:5000/health
```

**If it works:** You'll see JSON with server status ✅
**If it doesn't work:** The server isn't running ❌

### Method 3: Check Port 5000
Run this command:
```cmd
netstat -ano | findstr :5000
```

**If you see output:** Server is running ✅
**If no output:** Server is NOT running ❌

## Common Issues

### Issue 1: Port Already in Use
**Error:** `Address already in use`

**Fix:**
1. Close the other application using port 5000
2. Or change port in `media_bias_analyzer.py` (line 824) to `port=5001`

### Issue 2: Python Command Not Found
**Error:** `'py' is not recognized`

**Fix:** Try one of these:
```cmd
python media_bias_analyzer.py
python3 media_bias_analyzer.py
```

### Issue 3: Dependencies Missing
**Error:** `No module named 'flask'`

**Fix:**
```cmd
pip install Flask Flask-Cors vaderSentiment
```

Or install everything:
```cmd
pip install -r requirements.txt
```

### Issue 4: Server Starts But Still Getting Error
**Possible causes:**
1. Browser cache - Try refreshing (Ctrl+F5)
2. Firewall blocking - Allow Python through Windows Firewall
3. Wrong URL - Make sure frontend uses `http://127.0.0.1:5000`

## Quick Checklist

Before analyzing articles, make sure:
- [ ] Backend server is running (see terminal window)
- [ ] Server shows "Running on http://127.0.0.1:5000"
- [ ] Server window is kept open (don't close it!)
- [ ] Browser can access http://127.0.0.1:5000/health
- [ ] No firewall blocking port 5000

## Still Having Issues?

1. **Check server logs** - Look at the server window for error messages
2. **Test connection** - Try http://127.0.0.1:5000/health in browser
3. **Check browser console** - Press F12, look for errors in Console tab
4. **Restart everything** - Close all windows, start fresh

## Summary

**The Key Point:**
- ✅ Backend server MUST be running in a terminal window
- ✅ Keep that window open while using the system
- ✅ Server runs on http://127.0.0.1:5000
- ✅ Frontend connects to the server to analyze articles

**Use `START_AND_OPEN.bat` for easiest startup!**

