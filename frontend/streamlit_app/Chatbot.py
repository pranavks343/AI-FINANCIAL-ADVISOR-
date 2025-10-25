# Chatbot.py
import streamlit as st
from openai import OpenAI
import os
from config import OPENAI_API_KEY

# Initialize OpenAI client with error handling
try:
    if OPENAI_API_KEY:
        client = OpenAI(api_key=OPENAI_API_KEY)
    else:
        client = None
except Exception as e:
    client = None
    st.error(f"OpenAI initialization error: {str(e)}")

def get_advice(prompt):
    if not client:
        return "❌ OpenAI API key not configured. Please set your OPENAI_API_KEY environment variable."
    
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a financial advisor."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error getting advice: {str(e)}"

def show_chatbot():
    st.title("🤖 AI Financial Chatbot")
    st.markdown("Ask any financial question (investments, credit, planning) and get instant GPT-powered advice!")
    
    if not OPENAI_API_KEY:
        st.error("⚠️ **OpenAI API Key Required**")
        st.markdown("""
        To use the AI chatbot, you need to set up your OpenAI API key:
        
        1. **Get an API key**: Visit [OpenAI Platform](https://platform.openai.com/api-keys)
        2. **Set environment variable**: 
           - **Windows**: `set OPENAI_API_KEY=your_key_here`
           - **Mac/Linux**: `export OPENAI_API_KEY=your_key_here`
        3. **Or create a .env file** in the project root:
           ```
           OPENAI_API_KEY=your_key_here
           ```
        4. **Restart the application**
        """)
        return

    user_input = st.text_area("Type your question here:", "What are good investment options for 2025?")
    
    if st.button("Ask"):
        with st.spinner("Thinking..."):
            reply = get_advice(user_input)
            st.success("💡 Answer:")
            st.markdown(reply)
