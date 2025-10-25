#!/usr/bin/env python3
"""
AI Financial Advisor - Unified Application Runner
This script can run either the Streamlit frontend or FastAPI backend
"""

import sys
import subprocess
import os
from pathlib import Path

def run_streamlit():
    """Run the Streamlit frontend application"""
    print("🚀 Starting Streamlit frontend...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "main.py"])

def run_fastapi():
    """Run the FastAPI backend application"""
    print("🚀 Starting FastAPI backend...")
    subprocess.run([sys.executable, "app.py"])

def run_both():
    """Run both frontend and backend (requires two terminals)"""
    print("🚀 Starting both frontend and backend...")
    print("Frontend will be available at: http://localhost:8501")
    print("Backend API will be available at: http://localhost:8000")
    print("\nStarting backend in background...")
    
    # Start backend in background
    backend_process = subprocess.Popen([sys.executable, "app.py"])
    
    # Wait a moment for backend to start
    import time
    time.sleep(3)
    
    # Start frontend
    print("Starting frontend...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "main.py"])

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python run.py frontend    - Run Streamlit frontend only")
        print("  python run.py backend     - Run FastAPI backend only") 
        print("  python run.py both        - Run both (backend in background)")
        return
    
    command = sys.argv[1].lower()
    
    if command == "frontend":
        run_streamlit()
    elif command == "backend":
        run_fastapi()
    elif command == "both":
        run_both()
    else:
        print(f"Unknown command: {command}")
        print("Available commands: frontend, backend, both")

if __name__ == "__main__":
    main()
