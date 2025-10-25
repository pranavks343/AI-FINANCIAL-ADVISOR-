#!/usr/bin/env python3
"""
API Key Setup Helper for AI Financial Advisor
This script helps you set up your OpenAI API key properly.
"""

import os
import sys
from pathlib import Path

def setup_api_key():
    """Interactive API key setup"""
    print("🔑 AI Financial Advisor - API Key Setup")
    print("=" * 50)
    
    # Check current API key
    current_key = os.getenv("OPENAI_API_KEY")
    if current_key and current_key != "your_openai_api_key_here":
        print(f"✅ API key is already set: {current_key[:10]}...")
        choice = input("Do you want to update it? (y/n): ").lower()
        if choice != 'y':
            return
    
    print("\n📋 To get your OpenAI API key:")
    print("1. Visit: https://platform.openai.com/api-keys")
    print("2. Sign in to your OpenAI account")
    print("3. Click 'Create new secret key'")
    print("4. Copy the key (it starts with 'sk-')")
    print("5. Keep it secure - you won't be able to see it again!")
    
    print("\n" + "=" * 50)
    
    # Get API key from user
    api_key = input("Enter your OpenAI API key: ").strip()
    
    if not api_key:
        print("❌ No API key provided. Exiting.")
        return
    
    if not api_key.startswith("sk-"):
        print("⚠️  Warning: API key should start with 'sk-'")
        confirm = input("Continue anyway? (y/n): ").lower()
        if confirm != 'y':
            return
    
    # Create .env file
    env_path = Path(__file__).parent / ".env"
    
    env_content = f"""# AI Financial Advisor Environment Variables
OPENAI_API_KEY={api_key}

# API Configuration
ADVISOR_API_BASE=http://localhost:8000
"""
    
    try:
        with open(env_path, "w") as f:
            f.write(env_content)
        print(f"✅ API key saved to {env_path}")
    except Exception as e:
        print(f"❌ Error saving API key: {e}")
        return
    
    # Set environment variable for current session
    os.environ["OPENAI_API_KEY"] = api_key
    print("✅ API key set for current session")
    
    print("\n🎉 Setup complete!")
    print("You can now use the AI Financial Advisor application.")
    print("\nTo start the application:")
    print("  python3 run.py both")

def test_api_key():
    """Test if the API key works"""
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "your_openai_api_key_here":
        print("❌ No valid API key found")
        return False
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        # Test with a simple request
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10
        )
        
        print("✅ API key is working correctly!")
        return True
        
    except Exception as e:
        print(f"❌ API key test failed: {e}")
        return False

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_api_key()
    else:
        setup_api_key()

if __name__ == "__main__":
    main()
