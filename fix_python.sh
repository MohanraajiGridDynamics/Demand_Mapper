#!/bin/bash

echo "================================================================================================"
echo "  🔧 FIXING PYTHON 3.13 + MONGODB ATLAS COMPATIBILITY ISSUE"
echo "================================================================================================"
echo ""

# Check current Python version
CURRENT_VERSION=$(python --version 2>&1 | grep -oE '[0-9]+\.[0-9]+')
echo "Current Python version: $CURRENT_VERSION"
echo ""

if [[ "$CURRENT_VERSION" == "3.13" ]]; then
    echo "⚠️  Python 3.13 detected - this causes MongoDB Atlas SSL errors!"
    echo ""
    echo "FIXING NOW..."
    echo ""
    
    # Check if pyenv is installed
    if command -v pyenv &> /dev/null; then
        echo "✅ pyenv found! Installing Python 3.12..."
        pyenv install 3.12.7 -s
        cd "$(dirname "$0")"
        pyenv local 3.12.7
        echo "✅ Python 3.12.7 set for this project"
    elif command -v brew &> /dev/null; then
        echo "✅ Homebrew found! Installing Python 3.12..."
        brew install python@3.12
        echo "✅ Python 3.12 installed via Homebrew"
        echo "⚠️  You may need to use 'python3.12' command explicitly"
    else
        echo "❌ Neither pyenv nor Homebrew found!"
        echo ""
        echo "Please install Python 3.12 manually:"
        echo "https://www.python.org/downloads/release/python-3127/"
        exit 1
    fi
    
    echo ""
    echo "================================================================================================"
    echo "  📦 RECREATING VIRTUAL ENVIRONMENT WITH PYTHON 3.12"
    echo "================================================================================================"
    echo ""
    
    cd backend
    
    # Remove old venv
    echo "Removing old Python 3.13 virtual environment..."
    rm -rf venv
    
    # Create new venv with Python 3.12
    if command -v pyenv &> /dev/null; then
        echo "Creating new virtual environment with Python 3.12..."
        python -m venv venv
    elif [ -f "/opt/homebrew/bin/python3.12" ]; then
        echo "Creating new virtual environment with Python 3.12 (Homebrew - Apple Silicon)..."
        /opt/homebrew/bin/python3.12 -m venv venv
    elif [ -f "/usr/local/bin/python3.12" ]; then
        echo "Creating new virtual environment with Python 3.12 (Homebrew - Intel)..."
        /usr/local/bin/python3.12 -m venv venv
    elif [ -f "/Library/Frameworks/Python.framework/Versions/3.12/bin/python3" ]; then
        echo "Creating new virtual environment with Python 3.12 (python.org)..."
        /Library/Frameworks/Python.framework/Versions/3.12/bin/python3 -m venv venv
    else
        echo "❌ Could not find Python 3.12 executable!"
        echo "Please install Python 3.12 and run this script again."
        exit 1
    fi
    
    # Activate and install dependencies
    source venv/bin/activate
    echo "Upgrading pip..."
    pip install --upgrade pip --quiet
    
    echo "Installing dependencies from requirements.txt..."
    pip install -r requirements.txt --quiet
    
    echo ""
    echo "================================================================================================"
    echo "  ✅ FIXED! PYTHON 3.12 ENVIRONMENT READY"
    echo "================================================================================================"
    echo ""
    echo "To start the backend:"
    echo "  cd backend"
    echo "  source venv/bin/activate"
    echo "  python run.py"
    echo ""
    echo "You should now see: ✅ Connected to MongoDB successfully (Python 3.12)"
    echo "================================================================================================"
    
else
    echo "✅ Python $CURRENT_VERSION is compatible with MongoDB Atlas!"
    echo ""
    echo "If you're still having issues, check:"
    echo "1. MongoDB connection string in .env file"
    echo "2. Network connectivity to MongoDB Atlas"
    echo "3. MongoDB Atlas IP whitelist (allow your IP or use 0.0.0.0/0 for testing)"
    echo ""
fi

