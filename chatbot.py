from groq import Groq
from config import Config

class Chatbot:
    def __init__(self):
        self.client=Groq(
            api_key=Config.GROQ_API_KEY
        )

    def generate_response(self,messages):
        try:
            response=self.client.chat.completions.create(
                        model=Config.MODEL,
                        messages=[
                            {
                                "role":"system",
                                "content":Config.SYSTEM_INSTRUCTIONS
                            },
                            *messages
                        ],
                        temperature=Config.TEMPERATURE,
                        max_tokens=Config.MAX_TOKENS,
                        stream=True
                    )
            return response
        except Exception as e:
            print(f"Error: {e}")
            return None