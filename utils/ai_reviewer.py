import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# Groq ka official API endpoint
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
def analyze_code(pr_diff):
    system_prompt = (
        "You are an expert Senior Software Engineer. Review the following GitHub Pull Request diff. "
        "Identify potential bugs, security flaws, performance issues, or bad coding practices. "
        "Keep your review clear, friendly, concise, and provide actionable bullet points in Markdown format."
    )
    
    payload = {
        "model": "llama-3.3-70b-versatile",  # Groq ka naya fast aur powerful model
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Here is the code diff to review:\n\n{pr_diff}"}
        ],
        "temperature": 0.2
    }
    try:
        response = requests.post(GROQ_URL, json=payload, headers={"Authorization": f"Bearer {GROQ_API_KEY}"})
        if response.status_code == 200:
            # Groq response json me 'choices' key ke andar text deta hai
            return response.json().get("choices", [{"message": "Could not generate review text."}])[0]["message"]
        else:
            return f"Error from Groq: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Failed to connect to Groq API. Error: {str(e)}"