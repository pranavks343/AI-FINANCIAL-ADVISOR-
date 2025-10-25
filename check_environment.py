#!/usr/bin/env python3
"""Check if the app is running in the correct environment"""

import sys
import os

print("=" * 60)
print("🔍 ENVIRONMENT CHECK")
print("=" * 60)

# Check Python path
print(f"\n📍 Python executable: {sys.executable}")
print(f"📍 Python version: {sys.version}")

# Check if in venv
in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
print(f"\n🐍 Running in virtual environment: {'✅ YES' if in_venv else '❌ NO'}")

if in_venv:
    print(f"   Virtual env path: {sys.prefix}")
else:
    print("   ⚠️  WARNING: Not using virtual environment!")
    print("   This is why pypdf is not found.")

# Check for required packages
print("\n📦 Package Check:")
packages = {
    'pypdf': 'pypdf',
    'unstructured': 'unstructured',
    'langchain': 'langchain',
    'langchain_community': 'langchain_community',
    'openai': 'openai',
    'streamlit': 'streamlit'
}

for display_name, import_name in packages.items():
    try:
        module = __import__(import_name)
        version = getattr(module, '__version__', 'unknown')
        print(f"   ✅ {display_name}: {version}")
    except ImportError:
        print(f"   ❌ {display_name}: NOT INSTALLED")

print("\n" + "=" * 60)
if not in_venv:
    print("❌ PROBLEM IDENTIFIED:")
    print("   The app is NOT running in the virtual environment!")
    print("\n💡 SOLUTION:")
    print("   1. Stop the current Streamlit app (Ctrl+C)")
    print("   2. Run: cd '/Users/pranavks/developed projects/AI FINANCIAL ADVISOR'")
    print("   3. Run: source venv/bin/activate")
    print("   4. Run: cd frontend/streamlit_app")
    print("   5. Run: streamlit run main.py")
else:
    print("✅ Environment is correct!")
print("=" * 60)

