#!/bin/bash

# Skechers Retail Companion - Quick Start Script
# This script starts both the Flask API and React frontend

echo "============================================================"
echo "🏪 SKECHERS RETAIL COMPANION - STARTING UI"
echo "============================================================"
echo ""

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️  Virtual environment not activated!"
    echo "   Run: source .venv/bin/activate"
    exit 1
fi

# Check if Flask is installed
if ! python -c "import flask" 2>/dev/null; then
    echo "📦 Installing Flask dependencies..."
    pip install flask flask-cors
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed!"
    echo "   Download from: https://nodejs.org/"
    exit 1
fi

# Check if npm dependencies are installed
if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing npm dependencies (this may take a minute)..."
    cd frontend
    npm install
    cd ..
fi

echo "✅ All dependencies ready!"
echo ""
echo "Starting servers..."
echo ""
echo "📡 Flask API will run on: http://localhost:5000"
echo "🌐 React UI will open on: http://localhost:3000"
echo ""
echo "⚠️  Keep this terminal window open!"
echo "⚠️  Press Ctrl+C to stop both servers"
echo ""
echo "============================================================"
echo ""

# Start Flask in background
python api_server.py &
API_PID=$!

# Wait a moment for API to start
sleep 2

# Start React (this will keep the script running)
cd frontend
npm start

# When React stops (Ctrl+C), kill the API server
kill $API_PID 2>/dev/null
