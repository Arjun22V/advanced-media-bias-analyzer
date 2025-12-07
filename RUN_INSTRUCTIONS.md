# How to Run the Media Bias Analyzer

## Quick Start (Windows)

### Option 1: Double-click the batch file
```
Double-click: START_SERVER.bat
```

### Option 2: Command Line
```cmd
py -3 media_bias_analyzer.py
```

### Option 3: Using Python directly
```cmd
python media_bias_analyzer.py
```

## Quick Start (Linux/Mac)

### Option 1: Run the script
```bash
chmod +x START_SERVER.sh
./START_SERVER.sh
```

### Option 2: Command Line
```bash
python3 media_bias_analyzer.py
```

## What Happens Next

1. **Server Starts** on `http://127.0.0.1:5000`
2. **Open Frontend**: Open `media_bias_frontend.html` in your web browser
3. **Upload Files**: Drag and drop articles (PDF, DOCX, TXT, HTML) or images
4. **Analyze**: Click "Analyze Media Bias" button
5. **View Results**: See comprehensive bias analysis

## Testing the Server

Once the server is running, test it:

### Health Check
Open in browser: `http://127.0.0.1:5000/health`

Or use curl:
```bash
curl http://127.0.0.1:5000/health
```

### API Information
Open in browser: `http://127.0.0.1:5000/`

## Troubleshooting

### Port 5000 Already in Use
If you see "Address already in use", either:
- Stop the existing server (Ctrl+C)
- Or change the port in `media_bias_analyzer.py`:
  ```python
  app.run(host='127.0.0.1', port=5001, debug=True)  # Change to 5001
  ```

### Python Not Found
- Install Python 3.8+ from python.org
- Make sure Python is in your PATH
- On Windows, try `py -3` instead of `python`

### Missing Dependencies
```bash
pip install -r requirements.txt
```

### Server Won't Start
Check error messages in the terminal. Common issues:
- Missing Flask: `pip install Flask Flask-Cors`
- Port conflict: Use different port
- Firewall blocking: Allow Python through firewall

## Using the System

### Via Web Interface (Recommended)
1. Start server (see above)
2. Open `media_bias_frontend.html` in browser
3. Upload files and analyze

### Via API (Advanced)
```bash
# Test with files
curl -X POST http://127.0.0.1:5000/analyze \
  -F "files=@test_article1.txt" \
  -F "files=@test_article2.txt"

# Test with JSON
curl -X POST http://127.0.0.1:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"articles": [{"text": "Your article text...", "source": "Test Source", "filename": "test.txt"}]}'
```

## Current Status

The server should now be running in the background!

✅ **Next Steps:**
1. Open `media_bias_frontend.html` in your browser
2. Or test the API at `http://127.0.0.1:5000/health`
3. Upload test files: `test_article1.txt` and `test_article2.txt`

## Need Help?

- Check `README.md` for full documentation
- Check `QUICKSTART.md` for quick start guide
- Check terminal output for error messages

