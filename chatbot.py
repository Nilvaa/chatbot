from groq import Groq
from config import Config

class Chatbot:
    def __init__(self):
        self.client=Groq(
            api_key=Config.GROQ_API_KEY
        )

    def generate_response(self,messages,temperature,max_tokens):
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
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=True
                    )
            return response
        except Exception as e:
            print(f"Error: {e}")
            return None