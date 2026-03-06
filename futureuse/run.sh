#!/bin/bash
# ThamizhiMorph Web UI - Linux/macOS Startup Script

echo ""
echo "========================================"
echo "ThamizhiMorph Web UI - Setup & Run"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python from: https://www.python.org/downloads/"
    exit 1
fi

echo "[1/5] Python found:"
python3 --version

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "[2/5] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment"
        exit 1
    fi
    echo "Virtual environment created successfully"
else
    echo "[2/5] Virtual environment already exists"
fi

# Activate virtual environment
echo "[3/5] Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "[4/5] Installing dependencies..."
pip install -r requirements.txt --quiet
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully"

# Check flookup
echo "[5/5] Checking flookup..."
if ! command -v flookup &> /dev/null; then
    echo "Warning: flookup not found in PATH"
    echo "You may need to install foma:"
    echo "  - macOS: brew install foma"
    echo "  - Linux: apt-get install foma-bin"
    echo "  - Or download from: https://fomafst.github.io/"
    echo ""
    read -p "Press Enter to continue anyway..."
else
    echo "flookup found successfully"
    echo ""
fi

# Start the application
echo ""
echo "========================================"
echo "Starting Flask Application..."
echo "========================================"
echo ""
echo "Visit: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
