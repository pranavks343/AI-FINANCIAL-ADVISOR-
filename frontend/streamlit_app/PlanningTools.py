# PlanningTools.py
import streamlit as st

# Configuration constants for flexibility
PLANNING_CONFIG = {
    'sip_goal': {
        'target_amount': {
            'min': 100000,
            'max': 10000000,
            'default': 500000,
            'step': 50000
        },
        'duration_years': {
            'min': 1,
            'max': 30,
            'default': 5
        },
        'expected_return': {
            'min': 6,
            'max': 20,
            'default': 12
        }
    },
    'retirement': {
        'current_age': {
            'min': 18,
            'max': 60,
            'default': 25
        },
        'retirement_age': {
            'min': 55,
            'max': 80,
            'default': 60
        },
        'monthly_expense': {
            'min': 5000,
            'max': 200000,
            'default': 25000,
            'step': 1000
        },
        'default_inflation': 6,
        'retirement_multiplier': 25,
        'months_per_year': 12
    }
}

def calculate_sip_goal(target, years, expected_return):
    months = years * PLANNING_CONFIG['retirement']['months_per_year']
    rate = expected_return / PLANNING_CONFIG['retirement']['months_per_year'] / 100
    sip = (target * rate) / ((1 + rate) ** months - 1)
    return round(sip, 2)

def calculate_retirement_corpus(current_age, retire_age, monthly_expense, inflation=None):
    if inflation is None:
        inflation = PLANNING_CONFIG['retirement']['default_inflation']
    
    years = retire_age - current_age
    future_expense = monthly_expense * ((1 + inflation / 100) ** years)
    multiplier = PLANNING_CONFIG['retirement']['retirement_multiplier']
    months_per_year = PLANNING_CONFIG['retirement']['months_per_year']
    retirement_corpus = future_expense * months_per_year * multiplier
    return round(retirement_corpus)

def show_planner():
    st.title("📈 Financial Planning Tools")

    planner_type = st.selectbox("Choose Tool", ["SIP Goal Planner", "Retirement Calculator"])

    if planner_type == "SIP Goal Planner":
        st.subheader("🎯 Monthly SIP to Reach Goal")
        
        # Generalized SIP inputs using configuration
        target_config = PLANNING_CONFIG['sip_goal']['target_amount']
        target = st.number_input(
            "Target Amount (₹)", 
            min_value=target_config['min'],
            max_value=target_config['max'],
            value=target_config['default'],
            step=target_config['step']
        )
        
        duration_config = PLANNING_CONFIG['sip_goal']['duration_years']
        years = st.slider(
            "Investment Duration (Years)", 
            min_value=duration_config['min'],
            max_value=duration_config['max'],
            value=duration_config['default']
        )
        
        return_config = PLANNING_CONFIG['sip_goal']['expected_return']
        return_rate = st.slider(
            "Expected Return (%)", 
            min_value=return_config['min'],
            max_value=return_config['max'],
            value=return_config['default']
        )

        if st.button("Calculate SIP"):
            sip = calculate_sip_goal(target, years, return_rate)
            st.success(f"🧾 You should invest ₹{sip:,} per month to reach ₹{target:,} in {years} years.")

    else:
        st.subheader("👴 Retirement Corpus Estimator")
        # Generalized retirement inputs using configuration
        age_config = PLANNING_CONFIG['retirement']['current_age']
        current_age = st.slider(
            "Current Age", 
            min_value=age_config['min'],
            max_value=age_config['max'],
            value=age_config['default']
        )
        retire_config = PLANNING_CONFIG['retirement']['retirement_age']
        retire_age = st.slider(
            "Retirement Age", 
            min_value=max(current_age + 1, retire_config['min']),
            max_value=retire_config['max'],
            value=max(current_age + 5, retire_config['default'])
        )
        expense_config = PLANNING_CONFIG['retirement']['monthly_expense']
        monthly_exp = st.number_input(
            "Current Monthly Expense (₹)", 
            min_value=expense_config['min'],
            max_value=expense_config['max'],
            value=expense_config['default'],
            step=expense_config['step']
        )
        
        # Optional inflation rate input
        default_inflation = PLANNING_CONFIG['retirement']['default_inflation']
        inflation_rate = st.slider(
            "Expected Inflation Rate (%)", 
            min_value=3,
            max_value=10,
            value=default_inflation,
            help=f"Default: {default_inflation}% per year"
        )

        if st.button("Estimate Retirement Need"):
            corpus = calculate_retirement_corpus(current_age, retire_age, monthly_exp, inflation_rate)
            multiplier = PLANNING_CONFIG['retirement']['retirement_multiplier']
            st.success(f"🪙 You’ll need approx ₹{corpus} by age {retire_age} to retire comfortably.")

