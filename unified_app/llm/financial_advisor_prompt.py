# llm/financial_advisor_prompt.py
from openai import OpenAI
import os

# Initialize OpenAI client with error handling
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    client = OpenAI(api_key=api_key)
else:
    client = None

def get_financial_advice(user_query):
    if not client:
        return "Error: OpenAI API key not configured. Please set OPENAI_API_KEY environment variable."
    
    prompt = f"""
    Act like a certified Indian financial advisor.
    Answer the following user query in clear, non-technical language:

    "{user_query}"

    Use bullet points or numbered list where needed.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert financial advisor."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"
