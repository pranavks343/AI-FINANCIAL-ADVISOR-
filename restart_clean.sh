#!/bin/bash
# Clean restart script - kills old processes and starts fresh with venv

echo "🔄 AI Financial Advisor - Clean Restart"
echo "=" * 60

# Step 1: Kill existing streamlit processes
echo "1️⃣ Stopping any existing Streamlit processes..."
pkill -9 streamlit 2>/dev/null
sleep 2

# Verify they're stopped
RUNNING=$(ps aux | grep streamlit | grep -v grep | wc -l)
if [ $RUNNING -eq 0 ]; then
    echo "   ✅ All Streamlit processes stopped"
else
    echo "   ⚠️  Some processes still running. Please close them manually."
    ps aux | grep streamlit | grep -v grep
fi

# Step 2: Get project root
PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"
echo ""
echo "2️⃣ Project root: $PROJECT_ROOT"

# Step 3: Check virtual environment
echo ""
echo "3️⃣ Checking virtual environment..."
if [ ! -d "$PROJECT_ROOT/venv" ]; then
    echo "   ❌ Virtual environment not found!"
    echo "   Creating virtual environment..."
    python3 -m venv "$PROJECT_ROOT/venv"
    source "$PROJECT_ROOT/venv/bin/activate"
    echo "   📦 Installing dependencies..."
    pip install -r "$PROJECT_ROOT/requirements.txt"
else
    echo "   ✅ Virtual environment found"
    source "$PROJECT_ROOT/venv/bin/activate"
    echo "   ✅ Virtual environment activated"
fi

# Step 4: Verify pypdf is available
echo ""
echo "4️⃣ Verifying pypdf installation..."
python3 -c "import pypdf; print('   ✅ pypdf version:', pypdf.__version__)" 2>/dev/null || {
    echo "   ❌ pypdf not found. Installing..."
    pip install pypdf unstructured
}

# Step 5: Check .env file
echo ""
echo "5️⃣ Checking API keys..."
if [ ! -f "$PROJECT_ROOT/.env" ]; then
    echo "   ⚠️  .env file not found"
else
    echo "   ✅ .env file found"
fi

# Step 6: Start Streamlit
echo ""
echo "6️⃣ Starting Streamlit with virtual environment..."
echo "   📍 Python: $(which python3)"
echo ""
echo "=" * 60
echo "🚀 Application starting..."
echo "=" * 60
echo ""

cd "$PROJECT_ROOT/frontend/streamlit_app"
streamlit run main.py

