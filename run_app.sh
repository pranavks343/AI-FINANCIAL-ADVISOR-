#!/bin/bash
# AI Financial Advisor - Startup Script

echo "🚀 Starting AI Financial Advisor..."
echo ""

# Get the project root directory
PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"

# Check if virtual environment exists
if [ ! -d "$PROJECT_ROOT/venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv "$PROJECT_ROOT/venv"
    echo "✅ Virtual environment created"
    echo "📦 Installing dependencies..."
    source "$PROJECT_ROOT/venv/bin/activate"
    pip install -r "$PROJECT_ROOT/requirements.txt"
else
    echo "✅ Using virtual environment"
    source "$PROJECT_ROOT/venv/bin/activate"
fi

# Check if .env exists
if [ ! -f "$PROJECT_ROOT/.env" ]; then
    echo "⚠️  Warning: .env file not found in project root"
    echo "Create a .env file with your API keys:"
    echo "  OPENAI_API_KEY=your_key_here"
    echo "  NEWS_API_KEY=your_key_here (optional)"
    echo ""
fi

# Navigate to frontend directory
cd "$PROJECT_ROOT/frontend/streamlit_app"

# Run Streamlit
echo "Starting Streamlit application..."
echo "Application will be available at: http://localhost:8501"
echo ""
streamlit run main.py


