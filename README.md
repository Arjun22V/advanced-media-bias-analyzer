# Advanced Media Bias Analyzer

An AI-powered system designed to analyze news articles and images for media bias. This tool can process multiple articles from different sources on the same topic and provide comprehensive bias analysis with detailed comparisons.

## Features

### Text Analysis
- **Multi-format Support**: Extract text from PDF, DOCX, TXT, and HTML files
- **Bias Detection**: Identify biased language, emotional manipulation, and opinionated framing
- **Tone Analysis**: Detect writing tone (neutral, emotional, aggressive, supportive, fearful, nationalist, political)
- **Bias Scoring**: Assign bias scores from 0.00 (completely neutral) to 1.00 (highly biased)
- **Confidence Scores**: Provide confidence levels for each analysis
- **Sentence-level Analysis**: Highlight exact sentences that show bias

### Article Comparison
- **Cross-source Comparison**: Compare how different newspapers present the same event
- **Difference Detection**: Identify differences in tone, vocabulary, and framing
- **Bias Ranking**: Determine which article is most/least biased

### Image Analysis
- **Visual Bias Detection**: Analyze images for emotional influence
- **Framing Analysis**: Detect fear framing, sympathy framing, and propaganda
- **Caption Generation**: Generate descriptive captions for images

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Start the Backend Server

```bash
python media_bias_analyzer.py
```

The server will start on `http://127.0.0.1:5000`

### Step 3: Open the Frontend

Open `media_bias_frontend.html` in your web browser, or serve it via a local web server:

```bash
# Using Python's built-in server
python -m http.server 8000
```

Then navigate to `http://localhost:8000/media_bias_frontend.html`

## Usage

### Via Web Interface

1. **Upload Files**: Drag and drop or click to select multiple files
   - Article files: PDF, DOCX, TXT, HTML
   - Image files: PNG, JPG, JPEG, GIF, BMP, WEBP

2. **Analyze**: Click the "Analyze Media Bias" button

3. **View Results**: 
   - Summary of overall bias across all sources
   - Individual article analysis with bias scores
   - Comparison of articles
   - Image analysis results

### Via API

#### POST `/analyze`

Analyze articles and images for bias.

**Request Format:**

**Option 1: File Upload (multipart/form-data)**
```
POST /analyze
Content-Type: multipart/form-data

files: [file1.pdf, file2.docx, image1.jpg, ...]
```

**Option 2: JSON Format**
```json
{
  "articles": [
    {
      "text": "Article content here...",
      "source": "Newspaper Name",
      "filename": "article.txt"
    }
  ],
  "images": [
    {
      "filename": "image.png",
      "content": "base64_encoded_image_data"
    }
  ]
}
```

**Response Format (Strict JSON):**
```json
{
  "summary": "High-level summary of overall media bias across all sources.",
  "articles": [
    {
      "filename": "string",
      "source": "string",
      "title": "string",
      "bias_score": 0.0,
      "confidence": 0.0,
      "tone": "string",
      "biased_sentences": ["sentence 1", "sentence 2"],
      "reason": "Clear explanation of why this article is biased or neutral"
    }
  ],
  "most_biased_source": "string",
  "least_biased_source": "string",
  "comparison_result": "Detailed comparison of how different sources framed the same topic",
  "images": [
    {
      "filename": "string",
      "caption": "string",
      "framing": "string",
      "bias_detected": true,
      "reason": "Explanation"
    }
  ]
}
```

#### GET `/health`

Check system health and available features.

```bash
curl http://127.0.0.1:5000/health
```

## Bias Score Interpretation

- **0.00 - 0.30**: Slight bias - Mostly neutral with occasional opinionated language
- **0.30 - 0.60**: Moderate bias - Clear opinionated language and emotional framing
- **0.60 - 1.00**: High bias - Strongly opinionated language, emotional manipulation, or one-sided presentation

## Output Format Details

The system returns analysis in a strict JSON format:

### Articles Array
Each article includes:
- **filename**: Name of the source file
- **source**: Newspaper/source name
- **title**: Extracted or inferred article title
- **bias_score**: Numerical score from 0.00 to 1.00
- **confidence**: Confidence level from 0.00 to 1.00
- **tone**: Detected writing tone
- **biased_sentences**: Array of sentences showing bias
- **reason**: Detailed explanation of bias assessment

### Comparison Results
- **most_biased_source**: Source name with highest bias score
- **least_biased_source**: Source name with lowest bias score
- **comparison_result**: Detailed textual comparison

### Images Array
Each image includes:
- **filename**: Name of the image file
- **caption**: Generated description
- **framing**: Detected framing type (neutral, fear framing, sympathy framing, etc.)
- **bias_detected**: Boolean indicating if bias was found
- **reason**: Explanation of the analysis

## Technical Details

### Text Analysis Methods
1. **Lexicon-based Analysis**: Checks for known bias words and phrases
2. **Sentiment Analysis**: Uses VADER sentiment analyzer
3. **Zero-shot Classification**: Uses transformer models for bias detection
4. **Tone Detection**: Analyzes emotional and political language patterns

### File Extraction
- **PDF**: Uses PyPDF2 library
- **DOCX**: Uses python-docx library
- **HTML**: Uses BeautifulSoup with lxml parser
- **TXT**: Direct UTF-8/latin-1 decoding

### Image Analysis
- Basic image metadata extraction
- Brightness/contrast analysis for framing detection
- (Future: Integration with vision models for deeper analysis)

## Limitations

1. **Language**: Currently optimized for English text
2. **Image Analysis**: Basic analysis; advanced vision models can be integrated
3. **Bias Detection**: Relies on lexical patterns and ML models; may have false positives/negatives
4. **Context**: May not fully capture nuanced cultural or political context

## Example Use Cases

1. **Academic Research**: Compare how different newspapers cover the same event
2. **Media Literacy**: Educate users about media bias and framing
3. **Journalism**: Self-check articles for potential bias
4. **Fact-checking**: Identify potentially biased sources

## API Endpoints

- `GET /` - API information
- `GET /health` - Health check and feature availability
- `POST /analyze` - Main analysis endpoint

## Dependencies

Key dependencies include:
- Flask: Web framework
- transformers: AI models for zero-shot classification
- vaderSentiment: Sentiment analysis
- PyPDF2: PDF extraction
- python-docx: DOCX extraction
- BeautifulSoup: HTML parsing
- Pillow: Image processing
- scikit-learn: Text analysis utilities
- TextBlob: Additional NLP capabilities

See `requirements.txt` for complete list.

## Notes

- The system is designed for academic and research validation
- Results should be interpreted critically and not as absolute truth
- Bias detection is inherently subjective and context-dependent
- Always verify claims and consider multiple sources

## License

This project is intended for research and educational purposes.

