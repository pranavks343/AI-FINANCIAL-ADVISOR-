# frontend/streamlit_app/modules/credit_score.py
"""
Credit Score calculation and tips module
"""

def calculate_utilization(spent: float, limit: float) -> float:
    """Calculate credit utilization percentage"""
    if limit == 0:
        return 0
    return round((spent / limit) * 100, 2)


def get_credit_tips(score: int, utilization: float, missed_payments: int) -> list:
    """Get personalized credit improvement tips based on user's profile"""
    tips = []
    
    # Score-based tips
    if score < 600:
        tips.append("🚨 Your score is in the 'Poor' range. Focus on building good credit habits immediately.")
        tips.append("Consider a secured credit card to rebuild your credit history.")
    elif score < 700:
        tips.append("📊 Your score is 'Fair'. With consistent good habits, you can improve to 'Good' range.")
    elif score < 750:
        tips.append("✅ Your score is 'Good'. You're on the right track!")
    else:
        tips.append("🌟 Excellent score! Maintain your good credit habits.")
    
    # Utilization-based tips
    if utilization > 50:
        tips.append("⚠️ High credit utilization (>50%)! This severely impacts your score. Try to pay down balances ASAP.")
        tips.append("Consider requesting a credit limit increase or spreading expenses across multiple cards.")
    elif utilization > 30:
        tips.append("⚠️ Credit utilization above 30% can hurt your score. Try to keep it below 30%.")
        tips.append("Pay off balances before the statement date to reduce reported utilization.")
    elif utilization > 10:
        tips.append("💡 Keep utilization under 10% for optimal credit score impact.")
    else:
        tips.append("✅ Excellent credit utilization! This helps your score significantly.")
    
    # Missed payments tips
    if missed_payments > 0:
        if missed_payments >= 3:
            tips.append("🚫 Multiple missed payments severely damage your score. Set up auto-pay to avoid future misses.")
        else:
            tips.append("⚠️ Missed payments hurt your score. Set up payment reminders or auto-pay.")
        tips.append("Payment history is 35% of your credit score - never miss a payment!")
    else:
        tips.append("✅ Great! No missed payments. Keep up the 100% on-time payment record.")
    
    # General tips
    tips.append("📅 Pay bills on or before the due date every month without fail.")
    tips.append("💳 Don't close old credit cards - credit age matters (15% of score).")
    tips.append("📊 Monitor your credit report regularly for errors or fraud.")
    tips.append("🔍 Limit hard inquiries - only apply for credit when necessary.")
    
    # Emergency tips for very low scores
    if score < 550:
        tips.append("🆘 Consider credit counseling services for professional guidance.")
        tips.append("Focus on paying down debt rather than taking new credit.")
    
    return tips


