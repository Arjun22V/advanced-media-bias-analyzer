"""
Advanced Media Bias Analyzer
Analyzes multiple news articles and images for media bias
Returns results in strict JSON format as specified
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import os
import io
import base64
from collections import defaultdict, Counter
from math import fabs
import math
from typing import List, Dict, Tuple, Optional
import json

# File extraction imports
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    from bs4 import BeautifulSoup
    HTML_AVAILABLE = True
except ImportError:
    HTML_AVAILABLE = False

try:
    from PIL import Image
    import requests
    IMAGE_AVAILABLE = True
except ImportError:
    IMAGE_AVAILABLE = False

# NLP/AI imports
try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    VADER_AVAILABLE = True
except ImportError:
    VADER_AVAILABLE = False
    SentimentIntensityAnalyzer = None

try:
    from transformers import pipeline
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    pipeline = None

try:
    from textblob import TextBlob
    TEXTBLOB_AVAILABLE = True
except ImportError:
    TEXTBLOB_AVAILABLE = False
    TextBlob = None

app = Flask(__name__)
# Configure CORS to allow all origins for local development
CORS(app, resources={r"/*": {"origins": "*"}})

# ==================== CONFIGURATION ====================
BIAS_THRESHOLD_NEUTRAL = 0.00
BIAS_THRESHOLD_SLIGHT = 0.30
BIAS_THRESHOLD_MODERATE = 0.60
BIAS_THRESHOLD_HIGH = 1.00

# ==================== LEXICONS ====================
BIAS_WORDS = {
    'obviously', 'clearly', 'undeniable', 'shocking', 'scandal', 'corrupt', 'traitor',
    'disgraceful', 'pathetic', 'hero', 'villain', 'miracle', 'conspiracy', 'agenda',
    'radical', 'extremist', 'alarmist', 'outrageous', 'biased', 'prejudiced', 'incompetent',
    'loathe', 'hate', 'despicable', 'unbelievable', 'attack', 'critics', 'scaremongering',
    'propaganda', 'fabricated', 'false', 'lies', 'unfair', 'escalating', 'escalate',
    'protect', 'negatively', 'tension', 'tensions', 'strong', 'advantage', 'betrayal',
    'outrage', 'condemn', 'demand', 'urgent', 'crisis', 'catastrophe', 'disaster'
}

EMOTIONAL_WORDS = {
    'fearful': {'fear', 'terror', 'panic', 'dread', 'horror', 'anxiety', 'worried', 'afraid'},
    'aggressive': {'attack', 'destroy', 'crush', 'defeat', 'overwhelm', 'dominate', 'conquer'},
    'nationalist': {'patriot', 'nation', 'country', 'homeland', 'sovereignty', 'national'},
    'political': {'party', 'democrat', 'republican', 'liberal', 'conservative', 'ideology'}
}

POS_WORDS = {'good', 'positive', 'benefit', 'successful', 'improve', 'strong', 'best', 'hope', 'support'}
NEG_WORDS = {'bad', 'negative', 'harm', 'fail', 'weak', 'worse', 'loss', 'problem', 'risk', 'danger', 'concern'}

# Initialize analyzers
vader_analyzer = SentimentIntensityAnalyzer() if VADER_AVAILABLE else None
zero_shot_pipeline = None

if TRANSFORMERS_AVAILABLE and pipeline:
    try:
        zero_shot_pipeline = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
    except Exception:
        zero_shot_pipeline = None

# ==================== TEXT PROCESSING ====================
def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences."""
    text = re.sub(r'\s+', ' ', (text or '')).strip()
    if not text:
        return []
    # Improved sentence splitting
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)
    return [p.strip() for p in parts if p.strip() and len(p.strip()) > 10]

def tokenize_words(text: str) -> List[str]:
    """Tokenize text into words."""
    return re.findall(r"[A-Za-z0-9']+", (text or '').lower())

def extract_title(text: str) -> str:
    """Extract title from article (first sentence or line)."""
    lines = text.split('\n')
    for line in lines[:5]:  # Check first 5 lines
        line = line.strip()
        if len(line) > 20 and len(line) < 200:
            return line
    sentences = split_into_sentences(text)
    if sentences:
        first = sentences[0]
        if len(first) < 200:
            return first
    return "Untitled Article"

def detect_tone(text: str) -> str:
    """Detect writing tone of the article."""
    words = tokenize_words(text)
    text_lower = text.lower()
    
    tones = {
        'neutral': 0,
        'emotional': 0,
        'aggressive': 0,
        'supportive': 0,
        'fearful': 0,
        'nationalist': 0,
        'political': 0
    }
    
    # Check for emotional words
    for word in words:
        if word in EMOTIONAL_WORDS.get('fearful', set()):
            tones['fearful'] += 1
            tones['emotional'] += 1
        if word in EMOTIONAL_WORDS.get('aggressive', set()):
            tones['aggressive'] += 1
            tones['emotional'] += 1
        if word in EMOTIONAL_WORDS.get('nationalist', set()):
            tones['nationalist'] += 1
        if word in EMOTIONAL_WORDS.get('political', set()):
            tones['political'] += 1
    
    # Check for supportive language
    pos_count = sum(1 for w in words if w in POS_WORDS)
    neg_count = sum(1 for w in words if w in NEG_WORDS)
    
    if pos_count > neg_count * 1.5:
        tones['supportive'] += pos_count
    
    # Use sentiment analysis if available
    if vader_analyzer:
        vs = vader_analyzer.polarity_scores(text)
        compound = vs.get('compound', 0)
        if abs(compound) > 0.5:
            tones['emotional'] += 1
        if compound > 0.3:
            tones['supportive'] += 1
        elif compound < -0.3:
            tones['aggressive'] += 1
    
    # Determine dominant tone
    max_tone = max(tones.items(), key=lambda x: x[1])
    if max_tone[1] == 0:
        return 'neutral'
    
    return max_tone[0]

def find_biased_sentences(text: str) -> List[str]:
    """Find sentences that show bias."""
    sentences = split_into_sentences(text)
    biased_sentences = []
    
    for sent in sentences:
        sent_lower = sent.lower()
        words = tokenize_words(sent)
        
        # Check for bias words
        bias_count = sum(1 for w in words if w in BIAS_WORDS)
        
        # Check for emotional language
        emotional_count = sum(1 for word_list in EMOTIONAL_WORDS.values() 
                            for w in words if w in word_list)
        
        # Use zero-shot if available
        bias_score = 0.0
        if zero_shot_pipeline:
            try:
                result = zero_shot_pipeline(sent, ["biased", "neutral", "opinionated"])
                if result['labels'][0] == 'biased':
                    bias_score = result['scores'][0]
            except Exception:
                pass
        
        # Determine if sentence is biased
        if bias_count > 0 or emotional_count > 2 or bias_score > 0.5:
            biased_sentences.append(sent)
    
    return biased_sentences

def calculate_bias_score(text: str) -> Tuple[float, float]:
    """
    Calculate bias score (0-1) and confidence (0-1).
    Returns: (bias_score, confidence)
    """
    if not text or len(text.strip()) < 50:
        return (0.0, 0.0)
    
    words = tokenize_words(text)
    sentences = split_into_sentences(text)
    
    if not words or not sentences:
        return (0.0, 0.0)
    
    # Factor 1: Bias word ratio
    bias_word_count = sum(1 for w in words if w in BIAS_WORDS)
    bias_ratio = bias_word_count / len(words)
    
    # Factor 2: Emotional language
    emotional_words = sum(1 for word_list in EMOTIONAL_WORDS.values() 
                         for w in words if w in word_list)
    emotional_ratio = emotional_words / len(words)
    
    # Factor 3: Sentiment polarity
    sentiment_score = 0.0
    if vader_analyzer:
        vs = vader_analyzer.polarity_scores(text)
        sentiment_score = abs(vs.get('compound', 0))
    
    # Factor 4: Zero-shot classification if available
    zero_shot_score = 0.0
    if zero_shot_pipeline and len(text) < 1000:
        try:
            result = zero_shot_pipeline(text[:500], ["biased", "neutral", "opinionated", "informative"])
            if result['labels'][0] == 'biased':
                zero_shot_score = result['scores'][0]
            elif result['labels'][0] == 'opinionated':
                zero_shot_score = result['scores'][0] * 0.6
        except Exception:
            pass
    
    # Combine factors
    weights = {
        'bias_words': 0.35,
        'emotional': 0.25,
        'sentiment': 0.20,
        'zero_shot': 0.20 if zero_shot_pipeline else 0.0
    }
    
    # Adjust weights if zero-shot not available
    if not zero_shot_pipeline:
        remaining = weights['zero_shot']
        weights['bias_words'] += remaining * 0.5
        weights['emotional'] += remaining * 0.5
        weights['zero_shot'] = 0.0
    
    raw_score = (
        weights['bias_words'] * min(bias_ratio * 50, 1.0) +
        weights['emotional'] * min(emotional_ratio * 30, 1.0) +
        weights['sentiment'] * sentiment_score +
        weights['zero_shot'] * zero_shot_score
    )
    
    bias_score = max(0.0, min(1.0, raw_score))
    
    # Calculate confidence based on text length and indicators
    confidence = min(1.0, (len(sentences) / 20.0) * 0.5 + 
                    (bias_word_count + emotional_words) / max(len(words), 1) * 100 * 0.5)
    confidence = max(0.3, min(1.0, confidence))
    
    return (round(bias_score, 2), round(confidence, 2))

def identify_key_claims(text: str) -> List[str]:
    """Identify main topic and key claims."""
    sentences = split_into_sentences(text)
    if not sentences:
        return []
    
    # Extract first few sentences as key claims
    key_claims = sentences[:3]
    
    # Also look for sentences with question words or claim indicators
    claim_indicators = ['claim', 'argue', 'state', 'report', 'according', 'said', 'reveals']
    for sent in sentences[3:10]:
        sent_lower = sent.lower()
        if any(indicator in sent_lower for indicator in claim_indicators):
            if len(key_claims) < 5:
                key_claims.append(sent)
    
    return key_claims[:5]

# ==================== FILE EXTRACTION ====================
def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from PDF file."""
    if not PDF_AVAILABLE:
        return ""
    
    try:
        pdf_file = io.BytesIO(file_content)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

def extract_text_from_docx(file_content: bytes) -> str:
    """Extract text from DOCX file."""
    if not DOCX_AVAILABLE:
        return ""
    
    try:
        docx_file = io.BytesIO(file_content)
        doc = Document(docx_file)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text.strip()
    except Exception as e:
        return f"Error extracting DOCX: {str(e)}"

def extract_text_from_html(file_content: bytes) -> str:
    """Extract text from HTML file."""
    if not HTML_AVAILABLE:
        return ""
    
    try:
        html_content = file_content.decode('utf-8', errors='ignore')
        soup = BeautifulSoup(html_content, 'lxml')
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        text = soup.get_text()
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        return text.strip()
    except Exception as e:
        return f"Error extracting HTML: {str(e)}"

def extract_text_from_txt(file_content: bytes) -> str:
    """Extract text from TXT file."""
    try:
        # Try UTF-8 first
        text = file_content.decode('utf-8')
    except UnicodeDecodeError:
        try:
            text = file_content.decode('latin-1')
        except UnicodeDecodeError:
            text = file_content.decode('utf-8', errors='ignore')
    return text.strip()

def extract_text_from_file(filename: str, file_content: bytes) -> str:
    """Extract text from file based on extension."""
    ext = os.path.splitext(filename)[1].lower()
    
    if ext == '.pdf':
        return extract_text_from_pdf(file_content)
    elif ext == '.docx':
        return extract_text_from_docx(file_content)
    elif ext in ['.html', '.htm']:
        return extract_text_from_html(file_content)
    elif ext == '.txt':
        return extract_text_from_txt(file_content)
    else:
        # Try as plain text
        return extract_text_from_txt(file_content)

# ==================== IMAGE ANALYSIS ====================
def analyze_image(image_data: bytes, filename: str) -> Dict:
    """
    Analyze image for visual bias.
    Returns analysis in the specified format.
    """
    if not IMAGE_AVAILABLE:
        return {
            "filename": filename,
            "caption": "Image analysis not available (Pillow not installed)",
            "framing": "unknown",
            "bias_detected": False,
            "reason": "Image analysis libraries not available"
        }
    
    try:
        image = Image.open(io.BytesIO(image_data))
        width, height = image.size
        
        # Basic image analysis
        # In a full implementation, you could use vision models here
        # For now, we provide structural analysis
        
        caption = f"Image ({width}x{height} pixels, {image.mode} mode)"
        
        # Check for common bias indicators in images
        bias_detected = False
        framing = "neutral"
        reason = "Image appears neutral"
        
        # Very basic heuristic: very dark or very bright images might indicate manipulation
        if image.mode in ['RGB', 'RGBA']:
            pixels = list(image.getdata())
            if pixels:
                avg_brightness = sum(sum(p[:3])/3 for p in pixels[:1000]) / min(len(pixels), 1000)
                if avg_brightness < 30:  # Very dark
                    framing = "fear framing"
                    bias_detected = True
                    reason = "Image is unusually dark, which may indicate fear framing"
                elif avg_brightness > 225:  # Very bright
                    framing = "sympathy framing"
                    bias_detected = True
                    reason = "Image is unusually bright, which may indicate sympathy framing"
        
        return {
            "filename": filename,
            "caption": caption,
            "framing": framing,
            "bias_detected": bias_detected,
            "reason": reason
        }
    except Exception as e:
        return {
            "filename": filename,
            "caption": f"Error analyzing image: {str(e)}",
            "framing": "unknown",
            "bias_detected": False,
            "reason": f"Could not analyze image: {str(e)}"
        }

# ==================== ARTICLE COMPARISON ====================
def detect_exaggeration(text: str) -> List[str]:
    """Detect exaggerated language in text."""
    exaggeration_indicators = [
        'catastrophic', 'disaster', 'crisis', 'unprecedented', 'devastating',
        'destroy', 'ruin', 'collapse', 'explode', 'surge', 'plummet',
        'massive', 'huge', 'enormous', 'tremendous', 'extreme'
    ]
    sentences = split_into_sentences(text)
    exaggerated = []
    
    for sent in sentences:
        sent_lower = sent.lower()
        if any(indicator in sent_lower for indicator in exaggeration_indicators):
            exaggerated.append(sent)
    
    return exaggerated

def detect_selective_omissions(articles: List[Dict]) -> List[str]:
    """Detect potential selective omissions by comparing article content."""
    if len(articles) < 2:
        return []
    
    # Extract key topics/facts from each article
    all_topics = []
    for article in articles:
        text = article.get('text', '')
        # Extract nouns and key phrases as "topics"
        sentences = split_into_sentences(text)
        # Simple heuristic: sentences with specific indicators
        topics = []
        for sent in sentences[:10]:  # Check first 10 sentences
            if any(word in sent.lower() for word in ['policy', 'decision', 'announce', 'report', 'said', 'according']):
                topics.append(sent[:100])  # First 100 chars as topic identifier
        all_topics.append(set(topics))
    
    omissions = []
    # Check if one article mentions topics others don't
    for i, article_topics in enumerate(all_topics):
        for j, other_article_topics in enumerate(all_topics):
            if i != j:
                missing_in_other = article_topics - other_article_topics
                if missing_in_other and len(missing_in_other) > 2:
                    source = articles[i].get('source', f'Article {i+1}')
                    omissions.append(f"{source} mentions {len(missing_in_other)} key points not found in other articles, suggesting possible selective emphasis.")
                    break  # Only report once per article pair
    
    return omissions[:3]  # Limit to 3

def compare_articles(articles: List[Dict]) -> Dict:
    """Compare multiple articles and identify differences."""
    if len(articles) < 2:
        return {
            "most_biased_source": "N/A",
            "least_biased_source": "N/A",
            "comparison_text": "Only one article provided. Comparison requires at least two articles."
        }
    
    # Find most and least biased
    sorted_articles = sorted(articles, key=lambda x: x.get('bias_score', 0), reverse=True)
    most_biased = sorted_articles[0]
    least_biased = sorted_articles[-1]
    
    # Compare tones
    tones = [a.get('tone', 'unknown') for a in articles]
    unique_tones = list(set(tones))
    tone_differences = f"Articles show different tones: {', '.join(unique_tones)}"
    
    # Compare vocabulary (simple keyword extraction)
    all_words = []
    all_keywords = []
    for article in articles:
        words = set(tokenize_words(article.get('text', '')))
        all_words.append(words)
        # Extract keywords (longer words, nouns)
        keywords = [w for w in words if len(w) > 6 and w not in ['the', 'that', 'which', 'would', 'should']]
        all_keywords.append(set(keywords[:20]))  # Top 20 keywords
    
    # Find unique words per article
    vocab_differences = []
    for i, keywords in enumerate(all_keywords):
        other_keywords = set()
        for j, other_article_keywords in enumerate(all_keywords):
            if i != j:
                other_keywords.update(other_article_keywords)
        unique = keywords - other_keywords
        if unique and len(unique) > 3:
            source = articles[i].get('source', f'Article {i+1}')
            vocab_differences.append(f"{source} uses unique vocabulary including: {', '.join(list(unique)[:5])}")
    
    # Detect exaggerations
    exaggerations = []
    for article in articles:
        text = article.get('text', '')
        exaggerated_sents = detect_exaggeration(text)
        if exaggerated_sents:
            source = article.get('source', 'Unknown')
            exaggerations.append(f"{source} contains {len(exaggerated_sents)} sentences with exaggerated language.")
    
    # Detect selective omissions
    omissions = detect_selective_omissions(articles)
    
    # Build comprehensive comparison text
    comparison_parts = [
        f"Analysis of {len(articles)} articles on the same topic reveals:",
        "",
        f"Tone Differences: {tone_differences}",
        "",
        f"Bias Scores range from {least_biased.get('bias_score', 0):.2f} ({least_biased.get('source', 'Least biased')}) to {most_biased.get('bias_score', 0):.2f} ({most_biased.get('source', 'Most biased')})."
    ]
    
    if vocab_differences:
        comparison_parts.extend([
            "",
            "Vocabulary and Framing Differences:",
            *[f"- {vd}" for vd in vocab_differences[:3]]
        ])
    
    if exaggerations:
        comparison_parts.extend([
            "",
            "Exaggeration Detection:",
            *[f"- {ex}" for ex in exaggerations[:3]]
        ])
    else:
        comparison_parts.append("")
        comparison_parts.append("No significant exaggerations detected across articles.")
    
    if omissions:
        comparison_parts.extend([
            "",
            "Selective Omission Analysis:",
            *[f"- {om}" for om in omissions[:3]]
        ])
    else:
        comparison_parts.append("")
        comparison_parts.append("No significant selective omissions detected. Articles cover similar key points.")
    
    # Add specific sentence examples
    if most_biased.get('biased_sentences'):
        comparison_parts.extend([
            "",
            f"Example of biased language from {most_biased.get('source', 'most biased source')}:",
            f'"{most_biased["biased_sentences"][0][:150]}..."'
        ])
    
    comparison_text = "\n".join(comparison_parts)
    
    return {
        "most_biased_source": most_biased.get('source', 'unknown'),
        "least_biased_source": least_biased.get('source', 'unknown'),
        "comparison_text": comparison_text.strip()
    }

# ==================== MAIN ANALYSIS FUNCTION ====================
def analyze_article(text: str, source: str = "Unknown", filename: str = "") -> Dict:
    """Comprehensive analysis of a single article."""
    if not text or len(text.strip()) < 50:
        return {
            "filename": filename,
            "source": source,
            "title": "Invalid Article",
            "bias_score": 0.0,
            "confidence": 0.0,
            "tone": "unknown",
            "biased_sentences": [],
            "reason": "Article text is too short or empty"
        }
    
    title = extract_title(text)
    bias_score, confidence = calculate_bias_score(text)
    tone = detect_tone(text)
    biased_sentences = find_biased_sentences(text)
    key_claims = identify_key_claims(text)
    
    # Generate reason with key claims context
    if bias_score < 0.01:
        reason = "No significant bias found. Article presents information in a neutral, factual manner."
    elif bias_score < 0.30:
        reason = f"Slight bias detected (score: {bias_score:.2f}). Article is mostly neutral with occasional opinionated language."
    elif bias_score < 0.60:
        reason = f"Moderate bias detected (score: {bias_score:.2f}). Article shows clear opinionated language and emotional framing."
    else:
        reason = f"High bias detected (score: {bias_score:.2f}). Article contains strongly opinionated language, emotional manipulation, or one-sided presentation."
    
    if biased_sentences:
        reason += f" Key biased sentences: {len(biased_sentences)} sentences show evidence of bias."
    
    # Add key claims context to reason if available
    if key_claims and len(key_claims) > 0:
        main_topic = key_claims[0][:100] if len(key_claims[0]) > 100 else key_claims[0]
        reason += f" Main topic focuses on: {main_topic}..."
    
    return {
        "filename": filename,
        "source": source,
        "title": title,
        "bias_score": bias_score,
        "confidence": confidence,
        "tone": tone,
        "biased_sentences": biased_sentences[:10],  # Limit to 10 sentences
        "reason": reason,
        "text": text  # Store for comparison
    }

# ==================== FLASK ROUTES ====================
@app.route('/')
def home():
    return jsonify({
        "status": "Media Bias Analyzer API",
        "endpoints": {
            "/analyze": "POST - Analyze articles and images",
            "/health": "GET - Health check"
        }
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "features": {
            "pdf_extraction": PDF_AVAILABLE,
            "docx_extraction": DOCX_AVAILABLE,
            "html_extraction": HTML_AVAILABLE,
            "image_analysis": IMAGE_AVAILABLE,
            "vader_sentiment": VADER_AVAILABLE,
            "transformers": TRANSFORMERS_AVAILABLE,
            "textblob": TEXTBLOB_AVAILABLE
        }
    })

@app.route('/frontend')
def frontend():
    """Serve the frontend HTML file."""
    try:
        with open('media_bias_frontend.html', 'r', encoding='utf-8') as f:
            return f.read(), 200, {'Content-Type': 'text/html; charset=utf-8'}
    except FileNotFoundError:
        return jsonify({"error": "Frontend file not found"}), 404

@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Main analysis endpoint.
    Accepts:
    - Multiple articles as text or files (PDF, DOCX, TXT, HTML)
    - Images for visual bias analysis
    Returns results in strict JSON format
    """
    try:
        articles_data = []
        images_data = []
        
        # Check if request has files
        if request.files:
            # Handle file uploads
            for file_key in request.files:
                file = request.files[file_key]
                if not file.filename:
                    continue
                
                filename = file.filename
                file_content = file.read()
                
                # Check if it's an image
                if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp')):
                    images_data.append({
                        'filename': filename,
                        'content': file_content
                    })
                else:
                    # Extract text from document
                    text = extract_text_from_file(filename, file_content)
                    if text:
                        articles_data.append({
                            'text': text,
                            'filename': filename,
                            'source': filename  # Use filename as source
                        })
        
        # Also check JSON data for direct text/articles
        json_data = request.get_json(silent=True) or {}
        
        # Handle articles as JSON
        if 'articles' in json_data:
            for article in json_data['articles']:
                text = article.get('text', '')
                if not text and 'content' in article:
                    text = article['content']
                if text:
                    articles_data.append({
                        'text': text,
                        'filename': article.get('filename', 'article.txt'),
                        'source': article.get('source', article.get('newspaper', 'Unknown'))
                    })
        
        # Handle single article as text
        if 'article' in json_data and not articles_data:
            articles_data.append({
                'text': json_data['article'],
                'filename': json_data.get('filename', 'article.txt'),
                'source': json_data.get('source', json_data.get('newspaper', 'Unknown'))
            })
        
        # Handle images from JSON (base64 encoded)
        if 'images' in json_data:
            for img_data in json_data['images']:
                if isinstance(img_data, dict):
                    filename = img_data.get('filename', 'image.png')
                    content = img_data.get('content', '')
                    if content.startswith('data:image'):
                        # Extract base64 part
                        header, encoded = content.split(',', 1)
                        content = base64.b64decode(encoded)
                    elif content:
                        content = base64.b64decode(content)
                    images_data.append({
                        'filename': filename,
                        'content': content
                    })
        
        if not articles_data:
            return jsonify({
                "error": "No articles provided. Please provide articles as files or in JSON format."
            }), 400
        
        # Analyze all articles
        analyzed_articles = []
        for article_data in articles_data:
            analyzed = analyze_article(
                article_data['text'],
                source=article_data.get('source', 'Unknown'),
                filename=article_data.get('filename', '')
            )
            analyzed_articles.append(analyzed)
        
        # Compare articles
        comparison = compare_articles(analyzed_articles)
        
        # Analyze images
        analyzed_images = []
        for img_data in images_data:
            analyzed = analyze_image(img_data['content'], img_data['filename'])
            analyzed_images.append(analyzed)
        
        # Generate summary
        bias_scores = [a['bias_score'] for a in analyzed_articles]
        avg_bias = sum(bias_scores) / len(bias_scores) if bias_scores else 0.0
        
        if avg_bias < 0.30:
            summary = f"Overall analysis of {len(analyzed_articles)} articles shows minimal media bias. Articles are generally neutral and factual."
        elif avg_bias < 0.60:
            summary = f"Overall analysis shows moderate bias across {len(analyzed_articles)} articles. Some sources show opinionated framing."
        else:
            summary = f"Overall analysis reveals significant bias across {len(analyzed_articles)} articles. Multiple sources show strong opinionated language and emotional manipulation."
        
        # Build response in strict JSON format
        response = {
            "summary": summary,
            "articles": [
                {
                    "filename": a['filename'],
                    "source": a['source'],
                    "title": a['title'],
                    "bias_score": a['bias_score'],
                    "confidence": a['confidence'],
                    "tone": a['tone'],
                    "biased_sentences": a['biased_sentences'],
                    "reason": a['reason']
                }
                for a in analyzed_articles
            ],
            "most_biased_source": comparison.get("most_biased_source", "N/A"),
            "least_biased_source": comparison.get("least_biased_source", "N/A"),
            "comparison_result": comparison.get("comparison_text", "No comparison available"),
            "images": analyzed_images
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Analysis failed: {str(e)}"
        }), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)

