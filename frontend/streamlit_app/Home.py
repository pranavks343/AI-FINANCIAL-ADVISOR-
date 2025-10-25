# Home.py
import streamlit as st

def show_home():
    st.title("💼 AI Financial Advisor")
    st.subheader("Welcome to your personalized financial assistant.")

    st.markdown("""
    - 📈 Track your portfolio in real-time  
    - 🧠 Ask questions to the AI financial advisor  
    - 📰 Stay updated with financial news and sentiment  
    - 📊 Plan your goals (SIP, Retirement)  
    - 💳 Learn to improve your credit score  
    """)

    st.success("Start by selecting a feature from the sidebar!")

if __name__ == "__main__":
    show_home()
