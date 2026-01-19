#!/bin/bash

# Setup script for Food Data Aggregation Application

echo "🍽️  Food Data Aggregation - Setup Script"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1)
if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi
echo "✅ $python_version"

# Setup Backend
echo ""
echo "📦 Setting up backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Initialize database
echo "Initializing database..."
python scripts/collect_data.py

echo ""
echo "✅ Backend setup complete!"
echo ""
echo "To start the backend server, run:"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python run.py"
echo ""

cd ..

# Frontend instructions
echo "📱 Frontend Setup"
echo "================="
echo ""
echo "To serve the frontend, run one of these commands from the frontend directory:"
echo "  python3 -m http.server 8080"
echo "  OR"
echo "  npx http-server -p 8080"
echo ""
echo "Then open http://localhost:8080 in your browser"
echo ""
