#!/bin/bash

echo "==================================="
echo " ThinkSpam - Quick Start (Linux/Mac)"
echo "==================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 not found. Please install Python 3.10+"
    exit 1
fi

echo "[1/5] Python detected"
echo ""

# Check virtual environment
if [ ! -d "venv" ]; then
    echo "[2/5] Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created"
else
    echo "[2/5] Virtual environment exists"
fi
echo ""

# Activate venv and install
echo "[3/5] Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt --quiet
echo "Dependencies installed"
echo ""

# Check Ollama
echo "[4/5] Checking Ollama..."
if ! curl -s http://localhost:11434/api/tags &> /dev/null; then
    echo "[WARNING] Ollama not running. Start with: ollama serve"
    echo ""
    read -p "Press any key to continue anyway..."
else
    echo "Ollama is running"
fi
echo ""

# Check credentials
if [ ! -f "credentials.json" ]; then
    echo "[WARNING] credentials.json not found"
    echo "Please follow SETUP.md to get Gmail API credentials"
    echo ""
    read -p "Press any key to continue anyway..."
fi

# Start app
echo "[5/5] Launching ThinkSpam..."
echo ""
echo "==================================="
echo " Opening browser at localhost:8501"
echo " Press Ctrl+C to stop"
echo "==================================="
echo ""

streamlit run app.py
