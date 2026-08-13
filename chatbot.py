import ollama
from config import Config

class Chatbot:
    def __init__(self):
        self.model="llama3.1:8b"

    def generate_response(self,messages,temperature,max_tokens,personality):
        try:
            system_prompt=(Config.SYSTEM_INSTRUCTIONS
                           +"\n\n"
                           +Config.PERSONALITIES.get(personality,""))
            response=ollama.chat(
                        model=self.model,
                        messages=[
                            {
                                "role":"system",
                                "content":system_prompt
                            },
                            *messages
                        ],
                        options={
                            "temperature":temperature,
                            "num_predict":max_tokens
                        },
                        stream=True
                    )
            return response
        except Exception as e:
            print(f"Error: {e}")
            return None