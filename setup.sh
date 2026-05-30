#!/bin/bash
# JobMatchAI — One-command setup script
# Run: chmod +x setup.sh && ./setup.sh

set -e

echo "🎯 JobMatchAI Setup"
echo "==================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3.10+ is required. Install it first."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "✅ Python $PYTHON_VERSION found"

# Check Node
if ! command -v node &> /dev/null; then
    echo "❌ Node.js 18+ is required. Install it first."
    exit 1
fi

NODE_VERSION=$(node --version)
echo "✅ Node $NODE_VERSION found"

echo ""
echo "📦 Setting up Backend..."
echo "------------------------"

cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "  ✅ Virtual environment created"
fi

# Install dependencies
./venv/bin/pip install -r requirements.txt -q
echo "  ✅ Python dependencies installed"

# Download SpaCy model
./venv/bin/python -m spacy download en_core_web_sm -q
echo "  ✅ SpaCy model downloaded"

# Pre-download Sentence-BERT model
./venv/bin/python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')" 2>/dev/null
echo "  ✅ Sentence-BERT model cached (~90MB)"

cd ..

echo ""
echo "🎨 Setting up Frontend..."
echo "-------------------------"

cd frontend
npm install --silent
echo "  ✅ Node dependencies installed"

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "  Terminal 1: cd backend && ./venv/bin/uvicorn main:app --reload --port 8000"
echo "  Terminal 2: cd frontend && npm run dev"
echo ""
echo "Then open: http://localhost:5173"
echo ""
