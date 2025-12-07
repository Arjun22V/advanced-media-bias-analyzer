"""
Simple startup script for the Media Bias Analyzer
"""
import sys
import os

def check_dependencies():
    """Check if required dependencies are installed."""
    missing = []
    
    required_packages = {
        'flask': 'Flask',
        'flask_cors': 'Flask-Cors',
        'vaderSentiment': 'vaderSentiment',
        'PIL': 'Pillow',
        'sklearn': 'scikit-learn',
    }
    
    optional_packages = {
        'PyPDF2': 'PDF extraction',
        'docx': 'DOCX extraction',
        'bs4': 'HTML extraction',
        'transformers': 'Advanced AI models',
        'textblob': 'TextBlob NLP',
    }
    
    print("Checking dependencies...")
    
    for module, name in required_packages.items():
        try:
            __import__(module)
            print(f"✓ {name} installed")
        except ImportError:
            print(f"✗ {name} MISSING (required)")
            missing.append(name)
    
    for module, feature in optional_packages.items():
        try:
            __import__(module)
            print(f"✓ {module} installed ({feature})")
        except ImportError:
            print(f"⚠ {module} not installed ({feature} will be unavailable)")
    
    if missing:
        print(f"\n❌ Missing required packages: {', '.join(missing)}")
        print("Please install them using: pip install -r requirements.txt")
        return False
    
    print("\n✅ All required dependencies are installed!")
    return True

if __name__ == '__main__':
    if not check_dependencies():
        sys.exit(1)
    
    print("\n" + "="*50)
    print("Starting Media Bias Analyzer...")
    print("="*50 + "\n")
    
    # Import and run the analyzer
    try:
        from media_bias_analyzer import app
        print("Backend server starting at http://127.0.0.1:5000")
        print("Open media_bias_frontend.html in your browser to use the interface")
        print("\nPress Ctrl+C to stop the server\n")
        app.run(host='127.0.0.1', port=5000, debug=True)
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)

