# app.py  -- updated with TF-IDF, Chi-Square, Sentiment polarity, N-Gram, z_Score
from flask import Flask, request, jsonify
from flask_cors import CORS
import difflib
import re
from collections import defaultdict, Counter
from math import fabs
import math

# Optional model imports (handled gracefully if not installed)
try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
except Exception:
    SentimentIntensityAnalyzer = None

try:
    from transformers import pipeline
except Exception:
    pipeline = None

# Optional NLP / ML libs
try:
    from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
    from sklearn.feature_selection import chi2
    SKLEARN_AVAILABLE = True
except Exception:
    TfidfVectorizer = None
    CountVectorizer = None
    chi2 = None
    SKLEARN_AVAILABLE = False

try:
    from textblob import TextBlob
    TEXTBLOB_AVAILABLE = True
except Exception:
    TextBlob = None
    TEXTBLOB_AVAILABLE = False

app = Flask(__name__)
CORS(app)

# -----------------------
# Config
# -----------------------
DEFAULT_BIAS_THRESHOLD = 0.0
TOP_K = 12  # number of top features/terms to return for TF-IDF / n-grams / chi2

# -----------------------
# Lexicons & helpers
# -----------------------
BIAS_WORDS = {
    'obviously','clearly','undeniable','shocking','scandal','corrupt','traitor',
    'disgraceful','pathetic','hero','villain','miracle','conspiracy','agenda',
    'radical','extremist','alarmist','outrageous','biased','prejudiced','incompetent',
    'loathe','hate','despicable','unbelievable','attack','critics','scaremongering',
    'propaganda','fabricated','false','lies',
    'unfair','escalating','escalate','protect','negatively','tension','tensions','strong','advantage'
}

BIAS_PHRASES = {
    'unfair competitive edge',
    'unfair competitive advantage',
    'negatively impact',
    'take strong measures',
    'escalating trade tensions'
}

POS_WORDS = {'good','positive','benefit','successful','improve','strong','best','hope','support','advantage','win','gain','promising','effective'}
NEG_WORDS = {'bad','negative','harm','fail','weak','worse','loss','problem','risk','danger','concern','criticize','attack','fear','angry'}

vader_analyzer = SentimentIntensityAnalyzer() if SentimentIntensityAnalyzer is not None else None

zero_shot_pipeline = None
if pipeline is not None:
    try:
        zero_shot_pipeline = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
    except Exception:
        zero_shot_pipeline = None

# -----------------------
# Text processing helpers
# -----------------------
def split_into_sentences(text):
    text = re.sub(r'\s+', ' ', (text or '')).strip()
    if not text:
        return []
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if p.strip()]

def tokenize_words(text):
    return re.findall(r"[A-Za-z0-9']+", (text or '').lower())

def compute_sentiment_score_lexicon(words):
    if not words:
        return 0.0
    pos = sum(1 for w in words if w in POS_WORDS)
    neg = sum(1 for w in words if w in NEG_WORDS)
    return (pos - neg) / max(1, len(words))

def compute_bias_word_ratio(words):
    if not words:
        return 0.0
    hits = sum(1 for w in words if w in BIAS_WORDS)
    return hits / max(1, len(words))

def compute_rule_bias(article_text, flagged_sections_count=0):
    sents = split_into_sentences(article_text)
    words = tokenize_words(article_text)
    total_sents = max(1, len(sents))

    bias_ratio = compute_bias_word_ratio(words)
    sentiment = compute_sentiment_score_lexicon(words)
    flagged_ratio = flagged_sections_count / total_sents

    w_bias, w_sent, w_flag = 0.55, 0.30, 0.15
    sent_component = fabs(sentiment)
    raw = (w_bias * bias_ratio) + (w_sent * sent_component) + (w_flag * flagged_ratio)
    score = max(0.0, min(1.0, raw))
    return {
        'bias_score': round(score, 4),
        'bias_word_ratio': round(bias_ratio, 6),
        'sentiment_score_lexicon': round(sentiment, 6),
        'flagged_ratio': round(flagged_ratio, 6),
        'sentence_count': len(sents),
        'word_count': len(words)
    }

def compute_vader_sentiment(article_text):
    if not vader_analyzer:
        return None
    vs = vader_analyzer.polarity_scores(article_text)
    return vs

def zero_shot_bias_check(text):
    if not zero_shot_pipeline:
        return None
    candidate_labels = ["biased", "neutral", "opinionated", "informative"]
    out = zero_shot_pipeline(text, candidate_labels, multi_label=False)
    return {'label': out['labels'][0], 'score': float(out['scores'][0])}

def sentence_differences(a1, a2):
    s1 = split_into_sentences(a1)
    s2 = split_into_sentences(a2)
    sm = difflib.SequenceMatcher(None, s1, s2)
    diffs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        diffs.append({
            'type': tag,
            'from_indices': [i1, i2],
            'to_indices': [j1, j2],
            'from_sentences': s1[i1:i2],
            'to_sentences': s2[j1:j2]
        })
    return diffs

# -----------------------
# Biased-word detector
# -----------------------
def compute_biased_words(article_text):
    sentences = split_into_sentences(article_text)
    found = defaultdict(lambda: {'count': 0, 'sentences': [], 'examples': []})

    phrases = sorted(BIAS_PHRASES, key=lambda s: -len(s))
    phrase_pattern = None
    if phrases:
        escaped_phrases = [re.escape(p) for p in phrases]
        phrase_pattern = re.compile(r'\b(' + '|'.join(escaped_phrases) + r')\b', flags=re.IGNORECASE)

    word_pattern = re.compile(r"[A-Za-z0-9']+")

    for idx, sent in enumerate(sentences):
        low_sent = sent.lower()
        consumed_spans = []

        if phrase_pattern:
            for m in phrase_pattern.finditer(low_sent):
                phrase = m.group(0).lower()
                entry = found[phrase]
                entry['count'] += 1
                if idx not in entry['sentences']:
                    entry['sentences'].append(idx)
                    entry['examples'].append(sent.strip())
                consumed_spans.append((m.start(), m.end()))

        def is_consumed(start, end):
            for a, b in consumed_spans:
                if start < b and end > a:
                    return True
            return False

        for m in word_pattern.finditer(low_sent):
            token = m.group(0)
            if token in BIAS_WORDS:
                if is_consumed(m.start(), m.end()):
                    continue
                entry = found[token]
                entry['count'] += 1
                if idx not in entry['sentences']:
                    entry['sentences'].append(idx)
                    entry['examples'].append(sent.strip())

    return {k: {'count': v['count'], 'sentences': v['sentences'], 'examples': v['examples']} for k, v in found.items()}

# -----------------------
# TF-IDF, N-grams, Chi-square, Sentiment polarity, z-score
# -----------------------
def compute_tfidf_top_terms(docs, top_k=TOP_K):
    if not SKLEARN_AVAILABLE:
        return {'error': 'scikit-learn not available'}
    vect = TfidfVectorizer(stop_words='english', max_features=1000)
    X = vect.fit_transform(docs)
    feature_names = vect.get_feature_names_out()
    sums = X.toarray().sum(axis=0)
    idx_sorted = sums.argsort()[::-1][:top_k]
    return [{'term': feature_names[i], 'score': float(round(sums[i], 6))} for i in idx_sorted]

def compute_ngrams_top(docs, ngram_range=(1,3), top_k=TOP_K):
    if not SKLEARN_AVAILABLE:
        return {'error': 'scikit-learn not available'}
    vect = CountVectorizer(ngram_range=ngram_range, stop_words='english', max_features=2000)
    X = vect.fit_transform(docs)
    counts = X.toarray().sum(axis=0)
    features = vect.get_feature_names_out()
    idx_sorted = counts.argsort()[::-1][:top_k]
    return [{'ngram': features[i], 'count': int(counts[i])} for i in idx_sorted]

def compute_chi2_top_by_sentence(article_text, top_k=TOP_K):
    """
    Build sentence-level dataset: sentences containing any bias word/phrase => label 1, others 0.
    Compute chi2 between term presence and label to find features that correlate with bias labels.
    """
    if not SKLEARN_AVAILABLE:
        return {'error': 'scikit-learn not available'}
    sents = split_into_sentences(article_text)
    if not sents:
        return {'error': 'no_sentences'}
    labels = []
    for s in sents:
        low = s.lower()
        has = any(w in low for w in BIAS_WORDS) or any(p in low for p in BIAS_PHRASES)
        labels.append(1 if has else 0)
    # If all labels same, chi2 is not applicable
    if all(l == labels[0] for l in labels):
        return {'warning': 'all_sentence_labels_equal', 'labels_unique': list(set(labels))}
    vect = CountVectorizer(ngram_range=(1,2), stop_words='english', max_features=2000)
    X = vect.fit_transform(sents)
    try:
        chi2_vals, p_vals = chi2(X, labels)
    except Exception as e:
        return {'error': f'chi2_failed: {str(e)}'}
    features = vect.get_feature_names_out()
    idx_sorted = chi2_vals.argsort()[::-1][:top_k]
    return [{'feature': features[i], 'chi2': float(round(chi2_vals[i], 6)), 'p_value': float(round(p_vals[i], 6))} for i in idx_sorted]

def compute_textblob_polarity(article_text):
    if not TEXTBLOB_AVAILABLE:
        return None
    tb = TextBlob(article_text)
    return {'polarity': round(tb.sentiment.polarity, 6), 'subjectivity': round(tb.sentiment.subjectivity, 6)}

def compute_z_scores_for_final_scores(scores):
    """Given list of numeric scores (e.g., [a, b]), compute z-scores."""
    n = len(scores)
    if n == 0:
        return []
    mean = sum(scores) / n
    var = sum((s - mean) ** 2 for s in scores) / n
    std = math.sqrt(var)
    if std == 0:
        return [0.0 for _ in scores]
    return [round((s - mean) / std, 6) for s in scores]

# -----------------------
# Zero-shot sentence aggregation (kept from original)
# -----------------------
def zero_shot_sentence_score(text, max_sentences=60):
    if not zero_shot_pipeline:
        return None

    sents = split_into_sentences(text)
    if not sents:
        return {'score': 0.0, 'per_sentence': []}

    if len(sents) > max_sentences:
        keep = []
        third = max(1, max_sentences // 3)
        keep.extend(sents[:third])
        mid = len(sents) // 2
        half = max(1, third // 2)
        keep.extend(sents[mid-half: mid+half])
        keep.extend(sents[-third:])
        sents = keep

    candidate_labels = ["biased", "neutral", "opinionated", "informative"]

    total_score = 0.0
    count = 0
    debug_per_sentence = []
    for sent in sents:
        try:
            out = zero_shot_pipeline(sent, candidate_labels, multi_label=False)
            lbl = out['labels'][0].lower()
            sc = float(out['scores'][0])
        except Exception:
            continue

        if lbl == 'biased':
            contribution = sc
        elif lbl == 'opinionated':
            contribution = sc * 0.7
        else:
            contribution = 0.0

        total_score += contribution
        count += 1
        debug_per_sentence.append({'sent': sent, 'label': lbl, 'score': round(sc, 4), 'contribution': round(contribution, 4)})

    if count == 0:
        return {'score': 0.0, 'per_sentence': debug_per_sentence}
    aggregated = total_score / count
    return {'score': round(aggregated, 4), 'per_sentence': debug_per_sentence}

# -----------------------
# Flask routes
# -----------------------
@app.route('/')
def home():
    return '✅ Flask bias analyzer running. POST /analyze with article1 & article2 (model optional: zero_shot|vader|rule). Extra metrics: tfidf, chi2 (sentence-level), ngrams, polarity (TextBlob/VADER), z_score.'

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json(force=True, silent=True) or {}
    a1 = data.get('article1', '')
    a2 = data.get('article2', '')
    model_choice = (data.get('model') or 'zero_shot').lower()
    flagged_A = int(data.get('flagged_A_count', 0) or 0)
    flagged_B = int(data.get('flagged_B_count', 0) or 0)
    threshold = float(data.get('threshold', DEFAULT_BIAS_THRESHOLD))

    if not a1 or not a2:
        return jsonify({'error': 'Please provide both article1 and article2.'}), 400

    diffs = sentence_differences(a1, a2)
    ruleA = compute_rule_bias(a1, flagged_A)
    ruleB = compute_rule_bias(a2, flagged_B)

    response = {
        'differences': diffs,
        'rule_based': {'article1': ruleA, 'article2': ruleB},
    }

    # --- MODEL CHOICE BRANCHES (existing) ---
    if model_choice == 'vader':
        if not vader_analyzer:
            return jsonify({'error': 'VADER not available on server. Install vaderSentiment.'}), 500
        vaderA = compute_vader_sentiment(a1)
        vaderB = compute_vader_sentiment(a2)
        response['vader'] = {'article1': vaderA, 'article2': vaderB}
        finalA = (ruleA['bias_score'] + abs(vaderA.get('compound', 0))) / 2.0
        finalB = (ruleB['bias_score'] + abs(vaderB.get('compound', 0))) / 2.0
        response['final'] = {'article1': {'bias_score': round(finalA,4)}, 'article2': {'bias_score': round(finalB,4)}}

    elif model_choice == 'zero_shot':
        if not zero_shot_pipeline:
            response['warning'] = 'Zero-shot pipeline not available. Returning rule-based scores.'
            response['final'] = {'article1': {'bias_score': ruleA['bias_score']}, 'article2': {'bias_score': ruleB['bias_score']}}
        else:
            zsA = zero_shot_sentence_score(a1)
            zsB = zero_shot_sentence_score(a2)

            scoreA = zsA['score'] if isinstance(zsA, dict) else float(zsA or 0.0)
            scoreB = zsB['score'] if isinstance(zsB, dict) else float(zsB or 0.0)

            response['zero_shot'] = {
                'article1': zsA,
                'article2': zsB
            }

            weight_zs = 0.7
            weight_rule = 0.3
            finalA = weight_zs * scoreA + weight_rule * ruleA['bias_score']
            finalB = weight_zs * scoreB + weight_rule * ruleB['bias_score']

            response['final'] = {'article1': {'bias_score': round(finalA, 4)}, 'article2': {'bias_score': round(finalB, 4)}}

    else:
        # fallback to rule-only
        response['final'] = {'article1': {'bias_score': ruleA['bias_score']}, 'article2': {'bias_score': ruleB['bias_score']}}

    finalA = response['final']['article1']['bias_score']
    finalB = response['final']['article2']['bias_score']

    # label: 'biased' if score > threshold (strictly greater than threshold)
    def label(score): return 'biased' if score > threshold else 'not_biased'

    response['verdict'] = {
        'article1_label': label(finalA),
        'article2_label': label(finalB),
        'which_more_biased': ('article1' if finalA > finalB else ('article2' if finalB > finalA else 'equal'))
    }

    # original biased words detector
    response['biased_words'] = {
        'article1': compute_biased_words(a1),
        'article2': compute_biased_words(a2)
    }

    # -----------------------
    # EXTRA METRICS (TF-IDF, n-grams, chi2, polarity, z-score)
    # -----------------------
    extra = {}
    docs = [a1, a2]

    # TF-IDF (top terms across both articles)
    try:
        extra['tfidf_top_terms'] = compute_tfidf_top_terms(docs, top_k=TOP_K)
    except Exception as e:
        extra['tfidf_top_terms'] = {'error': f'failed_tfidf: {str(e)}'}

    # N-grams (uni/bi/tri top across both articles)
    try:
        extra['top_ngrams_1_3'] = compute_ngrams_top(docs, ngram_range=(1,3), top_k=TOP_K)
        extra['top_ngrams_2_2'] = compute_ngrams_top(docs, ngram_range=(2,2), top_k=TOP_K)
    except Exception as e:
        extra['top_ngrams'] = {'error': f'failed_ngrams: {str(e)}'}

    # Chi-square at sentence level for each article separately
    try:
        chiA = compute_chi2_top_by_sentence(a1, top_k=TOP_K)
    except Exception as e:
        chiA = {'error': f'chi2_failed_article1: {str(e)}'}
    try:
        chiB = compute_chi2_top_by_sentence(a2, top_k=TOP_K)
    except Exception as e:
        chiB = {'error': f'chi2_failed_article2: {str(e)}'}
    extra['chi2_sentence_level'] = {'article1': chiA, 'article2': chiB}

    # Sentiment polarity via TextBlob (fallback to VADER already included earlier)
    try:
        tbA = compute_textblob_polarity(a1) if TEXTBLOB_AVAILABLE else None
    except Exception as e:
        tbA = {'error': f'textblob_failed: {str(e)}'}
    try:
        tbB = compute_textblob_polarity(a2) if TEXTBLOB_AVAILABLE else None
    except Exception as e:
        tbB = {'error': f'textblob_failed: {str(e)}'}
    extra['textblob_polarity'] = {'article1': tbA, 'article2': tbB}

    # Basic ngram frequency per article (top K)
    try:
        if SKLEARN_AVAILABLE:
            vect1 = CountVectorizer(ngram_range=(1,3), stop_words='english', max_features=2000)
            X1 = vect1.fit_transform([a1])
            freqs1 = X1.toarray().sum(axis=0)
            feats1 = vect1.get_feature_names_out()
            idx1 = freqs1.argsort()[::-1][:TOP_K]
            top1 = [{'ngram': feats1[i], 'count': int(freqs1[i])} for i in idx1]

            vect2 = CountVectorizer(ngram_range=(1,3), stop_words='english', max_features=2000)
            X2 = vect2.fit_transform([a2])
            freqs2 = X2.toarray().sum(axis=0)
            feats2 = vect2.get_feature_names_out()
            idx2 = freqs2.argsort()[::-1][:TOP_K]
            top2 = [{'ngram': feats2[i], 'count': int(freqs2[i])} for i in idx2]
        else:
            # fallback: simple token counting (unigram only)
            def top_tokens(text, k=TOP_K):
                tokens = tokenize_words(text)
                c = Counter([t for t in tokens if len(t) > 1])
                return [{'token': tok, 'count': cnt} for tok, cnt in c.most_common(k)]
            top1 = top_tokens(a1)
            top2 = top_tokens(a2)
        extra['top_ngrams_per_article'] = {'article1': top1, 'article2': top2}
    except Exception as e:
        extra['top_ngrams_per_article'] = {'error': f'failed_top_ngrams_per_article: {str(e)}'}

    # z-score for the final bias scores across the two articles
    try:
        zscores = compute_z_scores_for_final_scores([finalA, finalB])
        extra['final_score_z_scores'] = {'article1_z': zscores[0], 'article2_z': zscores[1]}
    except Exception as e:
        extra['final_score_z_scores'] = {'error': f'zscore_failed: {str(e)}'}

    # flag availability of optional libs for client to know
    extra['lib_availability'] = {
        'scikit_learn': SKLEARN_AVAILABLE,
        'textblob': TEXTBLOB_AVAILABLE,
        'vader': (vader_analyzer is not None),
        'zero_shot': (zero_shot_pipeline is not None)
    }

    response['extra_metrics'] = extra

    # No console prints — return all useful debug info in JSON for the frontend
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
