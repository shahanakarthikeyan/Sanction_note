#!/bin/bash
echo "============================================================"
echo "  ONGC Sanction Note Generator"
echo "============================================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed."
    echo "Install from https://www.python.org/downloads/"
    exit 1
fi

# Check API key
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "WARNING: ANTHROPIC_API_KEY is not set!"
    echo ""
    read -p "Enter your Anthropic API Key: " ANTHROPIC_API_KEY
    export ANTHROPIC_API_KEY
fi

echo ""
echo "Installing dependencies..."
pip3 install -r requirements.txt --quiet
echo ""

echo "Starting server on http://localhost:8000"
echo "Press Ctrl+C to stop."
echo ""

# Open browser
(sleep 2 && open http://localhost:8000 2>/dev/null || xdg-open http://localhost:8000 2>/dev/null) &

python3 backend/server.py
