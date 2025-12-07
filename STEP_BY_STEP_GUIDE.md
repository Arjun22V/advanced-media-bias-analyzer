# 📋 Step-by-Step Guide to Run Media Bias Analyzer

## 🎯 Complete Step-by-Step Instructions

### **STEP 1: Open Command Prompt / Terminal**

#### On Windows:
1. Press `Windows Key + R`
2. Type: `cmd`
3. Press Enter

#### OR:
- Press `Windows Key`
- Type: `Command Prompt`
- Click on "Command Prompt"

---

### **STEP 2: Navigate to Your Project Folder**

Copy and paste this command (press Enter after pasting):

```cmd
cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"
```

**OR** if that doesn't work, try:
```cmd
cd C:\Users\g.laxmi" "narsimha\OneDrive\Desktop\koushik" "project
```

**OR** manually navigate:
```cmd
cd C:\Users
cd "g.laxmi narsimha"
cd OneDrive
cd Desktop
cd "koushik project"
```

---

### **STEP 3: Check if Python is Installed**

Run this command:
```cmd
py -3 --version
```

**Expected output:** `Python 3.x.x`

**If you get an error:**
- Try: `python --version`
- Or: `python3 --version`
- If none work, you need to install Python first

---

### **STEP 4: Install Required Packages**

Run this command (this might take a few minutes):
```cmd
pip install Flask Flask-Cors vaderSentiment
```

**OR** install all packages:
```cmd
pip install -r requirements.txt
```

**Wait for installation to complete!**

---

### **STEP 5: Start the Backend Server**

Run this command:
```cmd
py -3 media_bias_analyzer.py
```

**You should see:**
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**✅ IMPORTANT:** Keep this window open! Don't close it!

---

### **STEP 6: Open the Web Interface**

#### Option A: Double-click the file
- Find `media_bias_frontend.html` in your project folder
- Double-click it to open in your browser

#### Option B: Right-click method
- Right-click on `media_bias_frontend.html`
- Select "Open with" → Choose your browser (Chrome, Firefox, Edge, etc.)

#### Option C: From Command Prompt (new window)
Open a NEW Command Prompt window and run:
```cmd
start media_bias_frontend.html
```

---

### **STEP 7: Use the System**

1. **Upload Files:**
   - Drag and drop article files (PDF, DOCX, TXT, HTML)
   - OR click to browse and select files

2. **Click "Analyze Media Bias" button**

3. **View Results:**
   - See bias scores
   - Read analysis
   - Compare articles

---

## 🚀 **EASIER WAY: Use the Batch File**

Instead of all the steps above, you can simply:

### **Double-click:** `START_AND_OPEN.bat`

This will automatically:
1. ✅ Start the server
2. ✅ Wait for it to be ready
3. ✅ Open the browser

**Just make sure:**
- Keep the server window open
- Wait a few seconds after double-clicking

---

## 📝 **Quick Command Reference**

Copy and paste these commands one by one:

```cmd
REM Step 1: Go to project folder
cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"

REM Step 2: Install packages (first time only)
pip install Flask Flask-Cors vaderSentiment

REM Step 3: Start server
py -3 media_bias_analyzer.py
```

Then in a new browser window, open:
- File: `media_bias_frontend.html`

---

## ✅ **Verification Steps**

### Check if server is running:

Open browser and go to:
```
http://127.0.0.1:5000/health
```

**If you see JSON data** → Server is running ✅
**If you see error** → Server is NOT running ❌

---

## 🔧 **Troubleshooting**

### Problem: "py is not recognized"
**Solution:**
```cmd
python media_bias_analyzer.py
```
Or:
```cmd
python3 media_bias_analyzer.py
```

### Problem: "No module named 'flask'"
**Solution:**
```cmd
pip install Flask Flask-Cors vaderSentiment
```

### Problem: "Port 5000 already in use"
**Solution:**
- Close other applications
- Or change port in `media_bias_analyzer.py` (line 825) to `port=5001`

### Problem: Can't find the project folder
**Solution:**
1. Open File Explorer
2. Navigate to: `C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project`
3. Right-click in the folder
4. Select "Open in Terminal" or "Open PowerShell window here"

---

## 📌 **Important Reminders**

1. ✅ **Server must be running** in a terminal window
2. ✅ **Keep the server window open** while using the system
3. ✅ **Two things running:**
   - Backend server (terminal window)
   - Frontend (web browser)

---

## 🎯 **Summary - Copy & Paste These Commands**

```cmd
cd "C:\Users\g.laxmi narsimha\OneDrive\Desktop\koushik project"
pip install Flask Flask-Cors vaderSentiment
py -3 media_bias_analyzer.py
```

Then open `media_bias_frontend.html` in your browser!

---

## 💡 **Even Easier: Use the Batch File**

Just **double-click:** `START_AND_OPEN.bat`

That's it! Everything starts automatically! 🚀

