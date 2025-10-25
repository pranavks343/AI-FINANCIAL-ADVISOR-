# CreditScoreTips.py
import streamlit as st
from modules.credit_score import calculate_utilization, get_credit_tips

# Configuration constants for flexibility
CREDIT_CONFIG = {
    'monthly_spend': {
        'min': 0,
        'max': 100000,
        'default': 15000,
        'step': 1000
    },
    'credit_limit': {
        'min': 10000,
        'max': 200000,
        'default': 50000,
        'step': 5000
    },
    'missed_payments': {
        'min': 0,
        'max': 12,
        'default': 1
    },
    'cibil_score': {
        'min': 300,
        'max': 900,
        'default': 650,
        'step': 5
    },
    'utilization_threshold': 30
}

def show_credit_score_tool():
    st.title("💳 Credit Score Booster")
    st.markdown("Use this tool to understand how credit card usage affects your **CIBIL score**.")

    st.subheader("📌 Input Your Details")
    
    # Generalized input controls using configuration
    spent = st.slider(
        "Monthly Card Spend (₹)", 
        min_value=CREDIT_CONFIG['monthly_spend']['min'],
        max_value=CREDIT_CONFIG['monthly_spend']['max'],
        value=CREDIT_CONFIG['monthly_spend']['default'],
        step=CREDIT_CONFIG['monthly_spend']['step']
    )
    
    limit = st.slider(
        "Credit Limit (₹)", 
        min_value=CREDIT_CONFIG['credit_limit']['min'],
        max_value=CREDIT_CONFIG['credit_limit']['max'],
        value=CREDIT_CONFIG['credit_limit']['default'],
        step=CREDIT_CONFIG['credit_limit']['step']
    )
    
    missed_payments = st.number_input(
        "Missed Payments in Last 12 Months", 
        min_value=CREDIT_CONFIG['missed_payments']['min'],
        max_value=CREDIT_CONFIG['missed_payments']['max'],
        value=CREDIT_CONFIG['missed_payments']['default']
    )
    
    score = st.slider(
        "Current CIBIL Score", 
        min_value=CREDIT_CONFIG['cibil_score']['min'],
        max_value=CREDIT_CONFIG['cibil_score']['max'],
        value=CREDIT_CONFIG['cibil_score']['default'],
        step=CREDIT_CONFIG['cibil_score']['step']
    )

    utilization = calculate_utilization(spent, limit)
    threshold = CREDIT_CONFIG['utilization_threshold']
    st.metric("💡 Credit Utilization", f"{utilization}%", 
              delta=f"- Reduce to < {threshold}%" if utilization > threshold else "+ Good")

    if st.button("Show Tips to Improve Score"):
        tips = get_credit_tips(score, utilization, missed_payments)
        st.success("📈 Personalized Tips:")
        for tip in tips:
            st.markdown(f"✅ {tip}")
