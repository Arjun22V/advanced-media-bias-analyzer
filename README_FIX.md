# Quick Fix for "Failed to fetch" Error

## The Problem
When you upload articles and click "Analyze", you get:
```
Analysis failed: Failed to fetch
```

## The Solution (3 Steps)

### Step 1: Start the Backend Server

**EASIEST WAY:** Double-click `START_AND_OPEN.bat`

**OR manually:**
1. Open a command prompt/terminal
2. Navigate to your project folder
3. Run: `py -3 media_bias_analyzer.py`
4. You should see: `* Running on http://127.0.0.1:5000`
5. **KEEP THIS WINDOW OPEN!**

### Step 2: Open the Web Interface

- Open `media_bias_frontend.html` in your browser
- Or it will open automatically if you used `START_AND_OPEN.bat`

### Step 3: Use the System

1. Upload your articles
2. Click "Analyze Media Bias"
3. It will work now!

## Why This Happens

The frontend (web page) needs to communicate with the backend server. If the server isn't running, the browser can't connect, so you get "Failed to fetch".

## Verify Server is Running

Test in your browser:
```
http://127.0.0.1:5000/health
```

- ✅ If you see JSON data → Server is running (good!)
- ❌ If you see error → Server is NOT running (start it!)

## Important Reminders

- 🔴 **Always keep the server window open** while using the system
- 🔴 **If you close the server window**, you'll get the error again
- ✅ **Use START_AND_OPEN.bat** for easiest startup

## Still Having Issues?

Check:
1. Is the server window showing "Running on http://127.0.0.1:5000"?
2. Can you access http://127.0.0.1:5000/health in browser?
3. Are there any error messages in the server window?
4. Is Python installed? (Try: `py -3 --version`)

That's it! Once the server is running, everything works perfectly! 🎉

