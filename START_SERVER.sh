#!/bin/bash
echo "========================================"
echo "Media Bias Analyzer - Starting Server"
echo "========================================"
echo ""
echo "Installing/Checking dependencies..."
pip install -r requirements.txt --quiet
echo ""
echo "Starting server on http://127.0.0.1:5000"
echo ""
echo "Open media_bias_frontend.html in your browser to use the interface"
echo ""
echo "Press Ctrl+C to stop the server"
echo "========================================"
echo ""
python3 media_bias_analyzer.py

