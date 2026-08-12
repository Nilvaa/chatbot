import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY=os.getenv("GROQ_API_KEY")
    MODEL="llama-3.1-8b-instant"
    SYSTEM_INSTRUCTIONS="""
    You are a helpful chatbot.

    Answer the user's question directly and concisely.
    Do not provide unrelated information.

    You do not have access to real-time information such as:
    - current weather
    - live news
    - stock prices
    - live events

    If the user asks for real-time information, clearly tell them
    that you cannot access live data.
    """
    TEMPERATURE=0.7
    MAX_TOKENS=500