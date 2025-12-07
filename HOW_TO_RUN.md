# 🚀 How to Run - Simple Step-by-Step Guide

## ⚡ Quick Start (Easiest Method)

**Just double-click:** `START_AND_OPEN.bat`

That's it! Everything starts automatically! ✅

---

## 📝 Manual Method (Step-by-Step)

### **Step 1: Open Command Prompt**

**On Windows:**
- Press `Windows Key + R`
- Type: `cmd`
- Press `Enter`

**OR:**
- Press `Windows Key`
- Type: `Command Prompt`
- Click on it

---

### **Step 2: Go to Your Project Folder**

Copy this command and paste it into Command Prompt:

```cmd
cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"
```

Press `Enter`

---

### **Step 3: Install Required Packages** (First time only)

Copy this command:

```cmd
pip install Flask Flask-Cors vaderSentiment
```

Press `Enter` and wait for installation to complete.

---

### **Step 4: Start the Server**

Copy this command:

```cmd
py -3 media_bias_analyzer.py
```

Press `Enter`

**You should see:**
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**⚠️ IMPORTANT:** Keep this window open! Don't close it!

---

### **Step 5: Open the Web Interface**

**Option A:** Double-click `media_bias_frontend.html` in your folder

**Option B:** Right-click `media_bias_frontend.html` → Open with → Browser

**Option C:** In a NEW Command Prompt, run:
```cmd
start media_bias_frontend.html
```

---

### **Step 6: Use the System**

1. Upload your article files (drag and drop or click to browse)
2. Click "Analyze Media Bias"
3. View your results!

---

## 📋 All Commands in Order

Copy and paste these commands one by one:

```cmd
cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"
```

```cmd
pip install Flask Flask-Cors vaderSentiment
```

```cmd
py -3 media_bias_analyzer.py
```

Then open `media_bias_frontend.html` in your browser!

---

## ✅ Verify Everything Works

### Check if server is running:

Open your browser and go to:
```
http://127.0.0.1:5000/health
```

- ✅ **If you see JSON data** → Server is running perfectly!
- ❌ **If you see error** → Server is not running (start it again)

---

## 🔧 Troubleshooting

### Problem: "py is not recognized"

**Solution:** Try this instead:
```cmd
python media_bias_analyzer.py
```

Or:
```cmd
python3 media_bias_analyzer.py
```

### Problem: "No module named 'flask'"

**Solution:** Install packages:
```cmd
pip install Flask Flask-Cors vaderSentiment
```

### Problem: "Port 5000 already in use"

**Solution:** 
- Close other applications
- Or change port in `media_bias_analyzer.py` (line 825)

### Problem: Can't find project folder

**Solution:**
1. Open File Explorer
2. Go to: `C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project`
3. Right-click in the folder
4. Select "Open in Terminal" or "Open PowerShell window here"

---

## 📌 Important Reminders

1. ✅ **Server must be running** - Look for the terminal window showing "Running on http://127.0.0.1:5000"
2. ✅ **Keep server window open** - Don't close it while using the system
3. ✅ **Two things running:**
   - Backend server (terminal window)
   - Frontend (web browser)

---

## 🎯 Summary

**Easiest way:** Double-click `START_AND_OPEN.bat`

**Manual way:** 
1. Open Command Prompt
2. Go to project folder
3. Install packages (first time)
4. Start server
5. Open web interface
6. Use the system!

---

## 💡 Quick Reference Card

```
1. Open Command Prompt
2. cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"
3. pip install Flask Flask-Cors vaderSentiment
4. py -3 media_bias_analyzer.py
5. Open media_bias_frontend.html in browser
6. Upload articles and analyze!
```

**That's it!** 🎉

