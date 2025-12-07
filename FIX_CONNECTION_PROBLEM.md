# Fix: Server Running But Still Getting Connection Error

## The Problem
Your server IS running, but you're still getting "Cannot connect to server" error.

## Common Causes & Solutions

### Issue 1: Browser Security (Most Common)
**Problem:** Opening HTML file directly (file://) can block fetch requests due to browser security.

**Solution: Access via HTTP instead**

**Option A: Use the built-in frontend route**
1. Make sure server is running
2. Open browser and go to:
   ```
   http://127.0.0.1:5000/frontend
   ```
3. This serves the HTML through the server (no CORS issues!)

**Option B: Use a simple HTTP server**
1. Open Command Prompt in your project folder
2. Run:
   ```cmd
   py -3 -m http.server 8000
   ```
3. Open browser and go to:
   ```
   http://127.0.0.1:8000/media_bias_frontend.html
   ```

### Issue 2: Server Crashed or Stopped
**Check:** Look at your server window. Does it show:
```
* Running on http://127.0.0.1:5000
```

**If NO:**
- Server crashed or stopped
- Restart it: `py -3 media_bias_analyzer.py`

**If YES but still errors:**
- Check for error messages in the server window
- Try the HTTP method above

### Issue 3: Browser Cache
**Solution:**
1. Press Ctrl+Shift+R (hard refresh)
2. Or clear browser cache
3. Try again

### Issue 4: Firewall Blocking
**Solution:**
1. Windows Firewall might be blocking
2. Allow Python through firewall when prompted
3. Or temporarily disable firewall to test

### Issue 5: Wrong Server Running
**Check:** Make sure you're running `media_bias_analyzer.py`, not `app.py`!

**Solution:**
- Stop any running servers
- Run: `py -3 media_bias_analyzer.py`

## Best Solution: Use HTTP Instead of File

### Method 1: Built-in Frontend Route (Easiest)
1. Start server: `py -3 media_bias_analyzer.py`
2. Open browser: `http://127.0.0.1:5000/frontend`
3. Use the interface - it will work!

### Method 2: Separate HTTP Server
1. Terminal 1: Start backend server
   ```cmd
   py -3 media_bias_analyzer.py
   ```

2. Terminal 2: Start frontend server
   ```cmd
   py -3 -m http.server 8000
   ```

3. Open browser: `http://127.0.0.1:8000/media_bias_frontend.html`

## Quick Test

Test if server is responding:
1. Open browser
2. Go to: `http://127.0.0.1:5000/health`
3. Should see JSON response

If this works but analyze doesn't, use the HTTP method above!

## Summary

**The easiest fix:**
- Start server: `py -3 media_bias_analyzer.py`
- Open: `http://127.0.0.1:5000/frontend` (instead of opening HTML file directly)

This avoids all browser security issues! ✅

