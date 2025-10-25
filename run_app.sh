#!/bin/bash
# AI Financial Advisor - Startup Script

echo "🚀 Starting AI Financial Advisor..."
echo ""

# Navigate to frontend directory
cd "$(dirname "$0")/frontend/streamlit_app"

# Check if .env exists
if [ ! -f "../../.env" ]; then
    echo "⚠️  Warning: .env file not found in project root"
    echo "Create a .env file with your API keys:"
    echo "  OPENAI_API_KEY=your_key_here"
    echo "  NEWS_API_KEY=your_key_here (optional)"
    echo ""
fi

# Run Streamlit
echo "Starting Streamlit application..."
echo "Application will be available at: http://localhost:8501"
echo ""
python3 -m streamlit run main.py


