#!/bin/bash

echo "🎵 Music Recommender - Quick Start Script"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
    echo "✓ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your Spotify API credentials!"
    echo "   1. Go to https://developer.spotify.com/dashboard"
    echo "   2. Create a new app"
    echo "   3. Copy your Client ID and Client Secret to .env"
    echo "   4. Add http://localhost:5000/callback as a Redirect URI"
    echo ""
    read -p "Press Enter to continue after setting up credentials..."
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create data directory
mkdir -p data

# Run demo
echo "🧪 Running demo to verify setup..."
echo ""
python demo.py

echo ""
echo "=========================================="
echo "🚀 Setup complete!"
echo ""
echo "To start the web application:"
echo "  1. source venv/bin/activate  (if not already activated)"
echo "  2. python app.py"
echo "  3. Open http://localhost:5000 in your browser"
echo ""
echo "Have fun discovering new music! 🎶"
