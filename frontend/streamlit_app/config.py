# frontend/streamlit_app/config.py
import os
from pathlib import Path

# Load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    # Check multiple possible .env locations
    possible_env_paths = [
        Path(__file__).parent.parent.parent / '.env',  # Project root
        Path(__file__).parent / '.env',  # Current directory
    ]
    
    for env_path in possible_env_paths:
        if env_path.exists():
            load_dotenv(env_path)
            break
except ImportError:
    # python-dotenv not installed, skip .env loading
    pass

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
