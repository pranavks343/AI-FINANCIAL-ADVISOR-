# pages/planning_tools.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

def sip_calculator():
    """SIP (Systematic Investment Plan) Calculator"""
    st.markdown("### 💰 SIP Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_investment = st.number_input(
            "Monthly Investment (₹):",
            min_value=100,
            value=5000,
            step=100
        )
        
        investment_period = st.number_input(
            "Investment Period (Years):",
            min_value=1,
            max_value=50,
            value=10,
            step=1
        )
    
    with col2:
        expected_return = st.number_input(
            "Expected Annual Return (%):",
            min_value=1.0,
            max_value=30.0,
            value=12.0,
            step=0.5
        )
        
        inflation_rate = st.number_input(
            "Expected Inflation Rate (%):",
            min_value=0.0,
            max_value=10.0,
            value=6.0,
            step=0.1
        )
    
    if st.button("Calculate SIP Returns"):
        # SIP calculation
        monthly_rate = expected_return / 100 / 12
        total_months = investment_period * 12
        
        # Future value of SIP
        if monthly_rate > 0:
            future_value = monthly_investment * (((1 + monthly_rate) ** total_months - 1) / monthly_rate) * (1 + monthly_rate)
        else:
            future_value = monthly_investment * total_months
        
        total_invested = monthly_investment * total_months
        total_returns = future_value - total_invested
        
        # Real value (adjusted for inflation)
        real_value = future_value / ((1 + inflation_rate/100) ** investment_period)
        
        # Display results
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Invested", f"₹{total_invested:,.0f}")
        
        with col2:
            st.metric("Future Value", f"₹{future_value:,.0f}")
        
        with col3:
            st.metric("Total Returns", f"₹{total_returns:,.0f}")
        
        with col4:
            st.metric("Real Value", f"₹{real_value:,.0f}")
        
        # Create SIP growth chart
        months = list(range(1, total_months + 1))
        invested_values = [monthly_investment * month for month in months]
        sip_values = []
        
        for month in months:
            if monthly_rate > 0:
                value = monthly_investment * (((1 + monthly_rate) ** month - 1) / monthly_rate) * (1 + monthly_rate)
            else:
                value = monthly_investment * month
            sip_values.append(value)
        
        # Create chart
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=invested_values, name='Total Invested', line=dict(color='blue')))
        fig.add_trace(go.Scatter(x=months, y=sip_values, name='SIP Value', line=dict(color='green')))
        
        fig.update_layout(
            title=f'SIP Growth Over {investment_period} Years',
            xaxis_title='Months',
            yaxis_title='Amount (₹)',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

def retirement_calculator():
    """Retirement Planning Calculator"""
    st.markdown("### 🏖️ Retirement Planning Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        current_age = st.number_input(
            "Current Age:",
            min_value=18,
            max_value=65,
            value=30,
            step=1
        )
        
        retirement_age = st.number_input(
            "Retirement Age:",
            min_value=50,
            max_value=80,
            value=60,
            step=1
        )
        
        current_savings = st.number_input(
            "Current Savings (₹):",
            min_value=0,
            value=100000,
            step=10000
        )
    
    with col2:
        monthly_income = st.number_input(
            "Current Monthly Income (₹):",
            min_value=10000,
            value=50000,
            step=1000
        )
        
        retirement_expenses = st.number_input(
            "Expected Monthly Expenses in Retirement (₹):",
            min_value=10000,
            value=40000,
            step=1000
        )
        
        expected_return = st.number_input(
            "Expected Annual Return (%):",
            min_value=1.0,
            max_value=20.0,
            value=8.0,
            step=0.5
        )
    
    if st.button("Calculate Retirement Plan"):
        years_to_retirement = retirement_age - current_age
        
        # Calculate required corpus
        monthly_rate = expected_return / 100 / 12
        retirement_months = 20 * 12  # Assuming 20 years of retirement
        
        if monthly_rate > 0:
            required_corpus = retirement_expenses * (((1 + monthly_rate) ** retirement_months - 1) / monthly_rate)
        else:
            required_corpus = retirement_expenses * retirement_months
        
        # Calculate required monthly SIP
        investment_months = years_to_retirement * 12
        
        # Future value of current savings
        if monthly_rate > 0:
            current_savings_future = current_savings * ((1 + expected_return/100) ** years_to_retirement)
        else:
            current_savings_future = current_savings
        
        # Required SIP amount
        remaining_corpus = required_corpus - current_savings_future
        
        if monthly_rate > 0 and remaining_corpus > 0:
            required_sip = remaining_corpus / ((((1 + monthly_rate) ** investment_months - 1) / monthly_rate) * (1 + monthly_rate))
        else:
            required_sip = remaining_corpus / investment_months
        
        # Display results
        st.markdown("#### 📊 Retirement Planning Results")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Required Corpus", f"₹{required_corpus:,.0f}")
        
        with col2:
            st.metric("Current Savings Future Value", f"₹{current_savings_future:,.0f}")
        
        with col3:
            st.metric("Required Monthly SIP", f"₹{max(0, required_sip):,.0f}")
        
        # Savings rate analysis
        savings_rate = (max(0, required_sip) / monthly_income) * 100
        
        st.markdown(f"#### 💡 Savings Rate Analysis")
        st.markdown(f"**Required Savings Rate:** {savings_rate:.1f}% of current income")
        
        if savings_rate > 50:
            st.warning("⚠️ High savings rate required. Consider increasing income or reducing retirement expenses.")
        elif savings_rate > 30:
            st.info("ℹ️ Moderate savings rate required. Review your budget to optimize savings.")
        else:
            st.success("✅ Achievable savings rate. You're on track for retirement!")

def goal_planner():
    """Goal-based Investment Planner"""
    st.markdown("### 🎯 Goal-based Investment Planner")
    
    # Goal input
    goal_name = st.text_input("Goal Name:", placeholder="e.g., House Purchase, Child's Education")
    goal_amount = st.number_input("Goal Amount (₹):", min_value=10000, value=1000000, step=10000)
    years_to_goal = st.number_input("Years to Achieve Goal:", min_value=1, max_value=50, value=5, step=1)
    expected_return = st.number_input("Expected Annual Return (%):", min_value=1.0, max_value=20.0, value=10.0, step=0.5)
    
    if st.button("Calculate Goal Investment"):
        # Calculate required monthly investment
        monthly_rate = expected_return / 100 / 12
        total_months = years_to_goal * 12
        
        if monthly_rate > 0:
            required_sip = goal_amount / ((((1 + monthly_rate) ** total_months - 1) / monthly_rate) * (1 + monthly_rate))
        else:
            required_sip = goal_amount / total_months
        
        # Display results
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Goal Amount", f"₹{goal_amount:,.0f}")
        
        with col2:
            st.metric("Time Period", f"{years_to_goal} years")
        
        with col3:
            st.metric("Required Monthly SIP", f"₹{required_sip:,.0f}")
        
        # Create goal progress chart
        months = list(range(1, total_months + 1))
        sip_values = []
        
        for month in months:
            if monthly_rate > 0:
                value = required_sip * (((1 + monthly_rate) ** month - 1) / monthly_rate) * (1 + monthly_rate)
            else:
                value = required_sip * month
            sip_values.append(value)
        
        # Create chart
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=sip_values, name='Investment Value', line=dict(color='green')))
        fig.add_hline(y=goal_amount, line_dash="dash", line_color="red", annotation_text="Goal Amount")
        
        fig.update_layout(
            title=f'Progress Towards {goal_name or "Your Goal"}',
            xaxis_title='Months',
            yaxis_title='Amount (₹)',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

def show_planner():
    st.title("📈 Financial Planning Tools")
    st.markdown("Plan your financial future with these comprehensive tools")
    
    # Tool selection
    tool = st.selectbox(
        "Select Planning Tool:",
        ["SIP Calculator", "Retirement Planning", "Goal-based Investment Planner"],
        index=0
    )
    
    if tool == "SIP Calculator":
        sip_calculator()
    elif tool == "Retirement Planning":
        retirement_calculator()
    elif tool == "Goal-based Investment Planner":
        goal_planner()
    
    # Financial planning tips
    st.markdown("### 💡 Financial Planning Tips")
    st.markdown("""
    <div class="info-box">
        <h4>Key Principles for Financial Success:</h4>
        <ul>
            <li><strong>Start Early</strong> - Time is your biggest ally in wealth creation</li>
            <li><strong>Consistency</strong> - Regular investments beat timing the market</li>
            <li><strong>Diversification</strong> - Spread your investments across different asset classes</li>
            <li><strong>Emergency Fund</strong> - Keep 6 months of expenses in liquid assets</li>
            <li><strong>Review Regularly</strong> - Adjust your plan based on life changes</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
