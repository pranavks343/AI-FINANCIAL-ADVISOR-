# pages/credit_score.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def credit_score_analyzer():
    """Credit Score Analysis Tool"""
    st.markdown("### 📊 Credit Score Analyzer")
    
    col1, col2 = st.columns(2)
    
    with col1:
        current_score = st.number_input(
            "Current Credit Score:",
            min_value=300,
            max_value=850,
            value=650,
            step=10
        )
        
        monthly_income = st.number_input(
            "Monthly Income (₹):",
            min_value=10000,
            value=50000,
            step=1000
        )
        
        existing_loans = st.number_input(
            "Existing Loan EMIs (₹):",
            min_value=0,
            value=15000,
            step=1000
        )
    
    with col2:
        credit_utilization = st.slider(
            "Credit Card Utilization (%):",
            min_value=0,
            max_value=100,
            value=30,
            step=5
        )
        
        payment_history = st.selectbox(
            "Payment History:",
            ["Excellent (100%)", "Good (95-99%)", "Fair (80-94%)", "Poor (<80%)"],
            index=1
        )
        
        credit_age = st.number_input(
            "Credit History Length (Years):",
            min_value=0,
            max_value=20,
            value=3,
            step=1
        )
    
    if st.button("Analyze Credit Score"):
        # Calculate credit score factors
        factors = {
            "Payment History": 0,
            "Credit Utilization": 0,
            "Credit Age": 0,
            "Credit Mix": 0,
            "New Credit": 0
        }
        
        # Payment History (35% weight)
        if "Excellent" in payment_history:
            factors["Payment History"] = 35
        elif "Good" in payment_history:
            factors["Payment History"] = 28
        elif "Fair" in payment_history:
            factors["Payment History"] = 20
        else:
            factors["Payment History"] = 10
        
        # Credit Utilization (30% weight)
        if credit_utilization <= 10:
            factors["Credit Utilization"] = 30
        elif credit_utilization <= 30:
            factors["Credit Utilization"] = 25
        elif credit_utilization <= 50:
            factors["Credit Utilization"] = 15
        else:
            factors["Credit Utilization"] = 5
        
        # Credit Age (15% weight)
        if credit_age >= 7:
            factors["Credit Age"] = 15
        elif credit_age >= 3:
            factors["Credit Age"] = 10
        else:
            factors["Credit Age"] = 5
        
        # Credit Mix (10% weight)
        if existing_loans > 0:
            factors["Credit Mix"] = 10
        else:
            factors["Credit Mix"] = 5
        
        # New Credit (10% weight)
        factors["New Credit"] = 8  # Assuming no recent applications
        
        total_score = sum(factors.values())
        
        # Display results
        st.markdown("#### 📈 Credit Score Analysis")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Calculated Score", f"{total_score}")
        
        with col2:
            score_category = "Excellent" if total_score >= 750 else "Good" if total_score >= 700 else "Fair" if total_score >= 650 else "Poor"
            st.metric("Score Category", score_category)
        
        with col3:
            improvement_needed = max(0, 750 - total_score)
            st.metric("Points to Excellent", improvement_needed)
        
        # Credit score factors chart
        fig = px.pie(
            values=list(factors.values()),
            names=list(factors.keys()),
            title="Credit Score Factors Breakdown"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Improvement recommendations
        st.markdown("#### 💡 Improvement Recommendations")
        
        recommendations = []
        
        if factors["Payment History"] < 30:
            recommendations.append("📅 **Pay all bills on time** - Set up automatic payments to avoid missed due dates")
        
        if factors["Credit Utilization"] < 25:
            recommendations.append("💳 **Reduce credit card usage** - Keep utilization below 30% of your credit limit")
        
        if factors["Credit Age"] < 10:
            recommendations.append("⏰ **Keep old accounts open** - Longer credit history improves your score")
        
        if factors["Credit Mix"] < 8:
            recommendations.append("🔄 **Diversify credit types** - Having different types of credit can help")
        
        if recommendations:
            for rec in recommendations:
                st.markdown(f"• {rec}")
        else:
            st.success("🎉 Your credit profile looks good! Keep up the excellent work!")

def credit_score_tips():
    """Credit Score Improvement Tips"""
    st.markdown("### 💡 Credit Score Improvement Tips")
    
    tips_data = {
        "Category": [
            "Payment History", "Credit Utilization", "Credit Age", 
            "Credit Mix", "New Credit", "Credit Monitoring"
        ],
        "Weight": [35, 30, 15, 10, 10, 0],
        "Tips": [
            "Pay all bills on time, every time",
            "Keep credit card balances below 30% of limit",
            "Don't close old credit accounts",
            "Have a mix of credit types (cards, loans)",
            "Limit new credit applications",
            "Monitor your credit report regularly"
        ]
    }
    
    df = pd.DataFrame(tips_data)
    
    # Display tips in an interactive table
    st.dataframe(df, use_container_width=True)
    
    # Detailed tips
    st.markdown("#### 📋 Detailed Tips")
    
    tip_categories = {
        "Payment History (35%)": [
            "Set up automatic payments for all recurring bills",
            "Pay at least the minimum amount due on time",
            "Contact creditors immediately if you can't make a payment",
            "Consider payment reminders and alerts"
        ],
        "Credit Utilization (30%)": [
            "Pay down existing balances before they're due",
            "Request credit limit increases (without using the extra credit)",
            "Pay off credit cards multiple times per month",
            "Keep balances low relative to your credit limits"
        ],
        "Credit Age (15%)": [
            "Keep your oldest credit accounts open",
            "Don't close accounts just because you're not using them",
            "Consider becoming an authorized user on someone else's account",
            "Be patient - time is your friend"
        ],
        "Credit Mix (10%)": [
            "Have a variety of credit types if possible",
            "Don't open new accounts just to improve credit mix",
            "Focus on managing existing accounts well first",
            "Consider installment loans if you need them"
        ],
        "New Credit (10%)": [
            "Only apply for credit when you need it",
            "Space out credit applications over time",
            "Shop for rates within a short time period",
            "Avoid opening multiple accounts at once"
        ]
    }
    
    for category, tips in tip_categories.items():
        with st.expander(category):
            for tip in tips:
                st.markdown(f"• {tip}")

def credit_score_simulator():
    """Credit Score Improvement Simulator"""
    st.markdown("### 🎯 Credit Score Improvement Simulator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        current_score = st.number_input(
            "Current Credit Score:",
            min_value=300,
            max_value=850,
            value=650,
            key="sim_current_score"
        )
        
        months_to_improve = st.slider(
            "Months to Improve:",
            min_value=1,
            max_value=24,
            value=12,
            step=1
        )
    
    with col2:
        payment_improvement = st.selectbox(
            "Payment History Improvement:",
            ["No change", "Pay 1 month on time", "Pay 3 months on time", "Pay 6 months on time"],
            index=0
        )
        
        utilization_improvement = st.selectbox(
            "Credit Utilization Improvement:",
            ["No change", "Reduce by 10%", "Reduce by 20%", "Reduce by 30%"],
            index=0
        )
    
    if st.button("Simulate Improvement"):
        # Calculate potential score improvement
        base_improvement = 0
        
        # Payment history improvement
        if "1 month" in payment_improvement:
            base_improvement += 10
        elif "3 months" in payment_improvement:
            base_improvement += 25
        elif "6 months" in payment_improvement:
            base_improvement += 40
        
        # Utilization improvement
        if "10%" in utilization_improvement:
            base_improvement += 15
        elif "20%" in utilization_improvement:
            base_improvement += 30
        elif "30%" in utilization_improvement:
            base_improvement += 45
        
        # Time factor
        time_factor = min(months_to_improve / 12, 1.0)
        total_improvement = int(base_improvement * time_factor)
        
        projected_score = min(850, current_score + total_improvement)
        
        # Display results
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Current Score", current_score)
        
        with col2:
            st.metric("Projected Score", projected_score)
        
        with col3:
            st.metric("Improvement", f"+{total_improvement}")
        
        # Create improvement chart
        months = list(range(0, months_to_improve + 1))
        scores = [current_score + (total_improvement * month / months_to_improve) for month in months]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=scores, name='Projected Score', line=dict(color='green')))
        fig.add_hline(y=750, line_dash="dash", line_color="blue", annotation_text="Excellent (750+)")
        fig.add_hline(y=700, line_dash="dash", line_color="orange", annotation_text="Good (700+)")
        
        fig.update_layout(
            title='Credit Score Improvement Projection',
            xaxis_title='Months',
            yaxis_title='Credit Score',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

def show_credit_score_tool():
    st.title("💳 Credit Score Tips & Tools")
    st.markdown("Improve your credit score with these comprehensive tools and tips")
    
    # Tool selection
    tool = st.selectbox(
        "Select Tool:",
        ["Credit Score Analyzer", "Improvement Tips", "Score Simulator"],
        index=0
    )
    
    if tool == "Credit Score Analyzer":
        credit_score_analyzer()
    elif tool == "Improvement Tips":
        credit_score_tips()
    elif tool == "Score Simulator":
        credit_score_simulator()
    
    # General credit score information
    st.markdown("### 📚 Understanding Credit Scores")
    st.markdown("""
    <div class="info-box">
        <h4>Credit Score Ranges:</h4>
        <ul>
            <li><strong>Excellent (750-850)</strong> - Best interest rates and loan approvals</li>
            <li><strong>Good (700-749)</strong> - Good rates, easy loan approval</li>
            <li><strong>Fair (650-699)</strong> - Decent rates, some restrictions</li>
            <li><strong>Poor (600-649)</strong> - Higher rates, limited options</li>
            <li><strong>Very Poor (300-599)</strong> - Difficult to get credit</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
