# pages/chatbot.py
import streamlit as st
import os
import time
from openai import OpenAI

# Get API key from environment
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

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
    
    # Initialize session state for chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
        st.markdown('<div class="error-box">⚠️ <strong>OpenAI API Key Required</strong></div>', unsafe_allow_html=True)
        
        # Quick setup option
        st.markdown("### 🚀 Quick Setup")
        st.markdown("""
        <div class="info-box">
            <h4>Easy Setup Options:</h4>
            <p><strong>Option 1: Use the setup script</strong></p>
            <p>Run this command in your terminal:</p>
            <pre>python3 setup_api_key.py</pre>
            
            <p><strong>Option 2: Manual setup</strong></p>
            <ol>
                <li><strong>Get an API key</strong>: Visit <a href="https://platform.openai.com/api-keys" target="_blank">OpenAI Platform</a></li>
                <li><strong>Set environment variable</strong>: 
                    <ul>
                        <li><strong>Mac/Linux</strong>: <code>export OPENAI_API_KEY=your_key_here</code></li>
                        <li><strong>Windows</strong>: <code>set OPENAI_API_KEY=your_key_here</code></li>
                    </ul>
                </li>
                <li><strong>Or create a .env file</strong> in the project root:
                    <pre>OPENAI_API_KEY=your_key_here</pre>
                </li>
                <li><strong>Restart the application</strong></li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
        # Test API key button
        if st.button("🧪 Test Current API Key"):
            try:
                from openai import OpenAI
                if OPENAI_API_KEY and OPENAI_API_KEY != "your_openai_api_key_here":
                    client = OpenAI(api_key=OPENAI_API_KEY)
                    response = client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=[{"role": "user", "content": "Hello"}],
                        max_tokens=10
                    )
                    st.success("✅ API key is working correctly!")
                else:
                    st.error("❌ No valid API key found")
            except Exception as e:
                st.error(f"❌ API key test failed: {str(e)}")
        
        return

    # Quick question suggestions
    st.markdown("### 💡 Quick Questions")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📈 Best investment options for 2025?", use_container_width=True):
            st.session_state.suggested_question = "What are the best investment options for 2025?"
        if st.button("💳 How to improve credit score?", use_container_width=True):
            st.session_state.suggested_question = "How can I improve my credit score?"
    
    with col2:
        if st.button("🏠 Should I buy a house now?", use_container_width=True):
            st.session_state.suggested_question = "Should I buy a house now or wait? What factors should I consider?"
        if st.button("💰 SIP vs Lump sum investment?", use_container_width=True):
            st.session_state.suggested_question = "What's better: SIP (Systematic Investment Plan) or lump sum investment?"

    # Chat interface
    st.markdown("### 💬 Ask Your Question")
    
    # Use suggested question if available
    default_question = st.session_state.get("suggested_question", "What are good investment options for 2025?")
    if "suggested_question" in st.session_state:
        del st.session_state.suggested_question
    
    user_input = st.text_area(
        "Type your question here:", 
        value=default_question,
        height=100,
        placeholder="Ask me anything about personal finance, investments, or financial planning..."
    )
    
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        ask_button = st.button("🤖 Ask AI", use_container_width=True, type="primary")
    
    with col2:
        clear_button = st.button("🗑️ Clear Chat", use_container_width=True)
    
    if clear_button:
        st.session_state.chat_history = []
        st.rerun()
    
    if ask_button and user_input.strip():
        with st.spinner("🤔 AI is thinking..."):
            try:
                reply = get_advice(user_input)
                
                # Add to chat history
                st.session_state.chat_history.append({
                    "question": user_input,
                    "answer": reply,
                    "timestamp": time.strftime("%H:%M:%S")
                })
                
                st.success("💡 AI Response:")
                st.markdown(reply)
                
            except Exception as e:
                st.error(f"❌ Error getting response: {str(e)}")
    
    # Display chat history
    if st.session_state.chat_history:
        st.markdown("### 📜 Chat History")
        
        for i, chat in enumerate(reversed(st.session_state.chat_history[-5:])):  # Show last 5 chats
            with st.expander(f"Q: {chat['question'][:50]}... ({chat['timestamp']})"):
                st.markdown(f"**Question:** {chat['question']}")
                st.markdown(f"**Answer:** {chat['answer']}")
    
    # Tips section
    st.markdown("### 💡 Tips for Better Results")
    st.markdown("""
    <div class="info-box">
        <ul>
            <li><strong>Be specific</strong> - Include your age, income, and financial goals</li>
            <li><strong>Ask follow-up questions</strong> - The AI can provide more detailed advice</li>
            <li><strong>Mention your risk tolerance</strong> - Conservative, moderate, or aggressive</li>
            <li><strong>Include time horizon</strong> - Short-term (1-2 years) or long-term (5+ years)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
