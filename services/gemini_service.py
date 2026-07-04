import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Get API key from .env
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Load the model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_summary(text):
    prompt = f"""
    Summarize the following text in a clear and concise way:

    {text}
    """

    response = model.generate_content(prompt)

    return response.text