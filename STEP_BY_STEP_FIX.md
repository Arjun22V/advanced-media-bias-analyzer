# ✅ Fix: "No module named 'flask'" Error

## The Problem
You're seeing: `ModuleNotFoundError: No module named 'flask'`

This means Flask (the web framework) is not installed.

## ✅ Solution

### **Method 1: Easiest - Use Batch File**

**Double-click:** `COMPLETE_SETUP.bat`

This will:
1. ✅ Install all required packages
2. ✅ Start the server  
3. ✅ Open the web interface

**That's it! Everything is automated!**

---

### **Method 2: Manual Installation**

#### **Step 1: Install Required Packages**

In your Command Prompt, copy and paste this command:

```cmd
pip install Flask Flask-Cors vaderSentiment
```

**Press Enter** and wait for installation (takes 1-2 minutes)

You should see:
```
Collecting Flask
Downloading Flask-x.x.x...
Installing collected packages...
Successfully installed Flask Flask-Cors vaderSentiment
```

#### **Step 2: Verify Installation**

Test if Flask is installed:

```cmd
py -3 -c "import flask; print('Flask installed!')"
```

If you see "Flask installed!" → Installation successful ✅

#### **Step 3: Start the Server**

Now run:

```cmd
py -3 media_bias_analyzer.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

✅ **Server is running!**

#### **Step 4: Open Web Interface**

Open your browser and go to:
```
http://127.0.0.1:5000/frontend
```

---

## 📋 All Commands (Copy-Paste)

Run these commands **one by one** in Command Prompt:

```cmd
pip install Flask Flask-Cors vaderSentiment
```

```cmd
py -3 media_bias_analyzer.py
```

Then open browser: `http://127.0.0.1:5000/frontend`

---

## 🔧 Troubleshooting

### Problem: "pip is not recognized"

**Solution:** Try:
```cmd
python -m pip install Flask Flask-Cors vaderSentiment
```

Or:
```cmd
py -3 -m pip install Flask Flask-Cors vaderSentiment
```

### Problem: "Permission denied"

**Solution:** 
1. Close Command Prompt
2. Right-click Command Prompt → "Run as administrator"
3. Try installation again

### Problem: Installation is slow

**Solution:** This is normal! First-time installation downloads packages from the internet. Just wait for it to complete.

### Problem: Still getting errors after installation

**Solution:**
1. Make sure you're using the same Python version
2. Try: `python -m pip install Flask Flask-Cors vaderSentiment`
3. Verify: `python -c "import flask; print('OK')"`

---

## ✅ Quick Checklist

After installation, verify:

- [ ] Packages installed (no errors during pip install)
- [ ] Flask import works: `py -3 -c "import flask"`
- [ ] Server starts: `py -3 media_bias_analyzer.py`
- [ ] Browser opens: `http://127.0.0.1:5000/frontend`

---

## 🎯 Summary

1. **Install packages:** `pip install Flask Flask-Cors vaderSentiment`
2. **Wait for installation** (1-2 minutes)
3. **Start server:** `py -3 media_bias_analyzer.py`
4. **Open browser:** `http://127.0.0.1:5000/frontend`

**OR just double-click:** `COMPLETE_SETUP.bat` 🚀

---

## 💡 Quick Tip

**Use the batch file for easiest setup:**
- Double-click: `COMPLETE_SETUP.bat`
- Everything installs and starts automatically!

