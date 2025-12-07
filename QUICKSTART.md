# Quick Start Guide

## Getting Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: Some packages like `transformers` and `torch` are large and may take time to download.

### Step 2: Start the Server

```bash
python media_bias_analyzer.py
```

Or use the startup script:

```bash
python run_analyzer.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Step 3: Open the Frontend

Simply open `media_bias_frontend.html` in your web browser.

**Or** serve it via a local server:

```bash
python -m http.server 8000
```

Then navigate to: `http://localhost:8000/media_bias_frontend.html`

## Testing the System

### Test 1: Quick Health Check

Open your browser and go to:
```
http://127.0.0.1:5000/health
```

This will show which features are available.

### Test 2: Upload Files via Web Interface

1. Open `media_bias_frontend.html`
2. Drag and drop some text files (TXT, PDF, DOCX, HTML)
3. Optionally add images (PNG, JPG, etc.)
4. Click "Analyze Media Bias"
5. View results!

### Test 3: Test via API (cURL)

```bash
# Test with text file
curl -X POST http://127.0.0.1:5000/analyze \
  -F "files=@article1.txt" \
  -F "files=@article2.txt"
```

## Example Article Format

Create a test file `test_article.txt`:

```
Breaking News: Government Announces New Policy

The government today announced a shocking new policy that will dramatically 
affect millions of citizens. Critics are calling it a disgraceful move that 
betrays public trust. The policy, which was clearly rushed through without 
proper consultation, has sparked outrage across the nation.
```

## Expected Output Format

The system returns results in this exact JSON format:

```json
{
  "summary": "Overall analysis shows...",
  "articles": [
    {
      "filename": "article1.txt",
      "source": "Unknown",
      "title": "Breaking News: Government Announces New Policy",
      "bias_score": 0.65,
      "confidence": 0.85,
      "tone": "aggressive",
      "biased_sentences": [
        "Critics are calling it a disgraceful move...",
        "The policy, which was clearly rushed through..."
      ],
      "reason": "High bias detected (score: 0.65)..."
    }
  ],
  "most_biased_source": "Unknown",
  "least_biased_source": "Unknown",
  "comparison_result": "Analysis of 1 articles...",
  "images": []
}
```

## Troubleshooting

### Issue: "Module not found" errors

**Solution**: Install missing packages:
```bash
pip install <package-name>
```

Or reinstall all:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: Server won't start (port 5000 in use)

**Solution**: Change the port in `media_bias_analyzer.py`:
```python
app.run(host='127.0.0.1', port=5001, debug=True)  # Use different port
```

### Issue: Transformers model download is slow

**Solution**: This is normal! The first run downloads AI models (~500MB). 
You can disable transformers by commenting out the import in the code.

### Issue: PDF extraction not working

**Solution**: Some PDFs are image-based (scanned). Install OCR tools for better extraction:
```bash
pip install pytesseract pdf2image
```

### Issue: Frontend can't connect to backend

**Solution**: 
1. Make sure the backend is running
2. Check the URL in the frontend JavaScript (should be `http://127.0.0.1:5000`)
3. Check browser console for CORS errors

## Features Available

✅ **Working out of the box:**
- Text analysis (TXT files)
- Basic bias detection
- Tone analysis
- Bias scoring

⚙️ **Requires optional packages:**
- PDF extraction (needs PyPDF2)
- DOCX extraction (needs python-docx)
- HTML extraction (needs beautifulsoup4)
- Advanced AI models (needs transformers)
- Image analysis (needs Pillow)

## Next Steps

1. **Read the full README.md** for detailed documentation
2. **Try different articles** to see how bias scores vary
3. **Compare multiple sources** on the same topic
4. **Experiment with the API** for custom integrations

## Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Run the health check endpoint to see available features
3. Check the browser console for frontend errors
4. Check the server logs for backend errors

Happy analyzing! 📰🔍

