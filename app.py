from dotenv import load_dotenv
import os
from google import genai
import streamlit as st
from google.genai import types
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
system_instruction="""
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
client=genai.Client(api_key=api_key)

st.title("CHATBOT")

if "messages" not in st.session_state:
    st.session_state.messages=[]

#display previous message

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

#user input 
user_prompt=st.chat_input("Ask something......")

if user_prompt:
    #display messages of user
    with st.chat_message("user"):
        st.write(user_prompt)

    #save user message
    st.session_state.messages.append({
        "role":"user",
        "content":user_prompt
    })

    #convert stored message to gemini format 
    contents=[]
    for message in st.session_state.messages:
        role = "user" if message["role"]=="user" else "model"

        contents.append(
            types.Content(
                role=role,
                parts=[
                types.Part.from_text(
                    text=message["content"]
                    )
                ]
            )
        )

    with st.chat_message("assistant"):
        response=client.models.generate_content_stream(
                model="gemini-3.6-flash",
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.7,
                    max_output_tokens=500
                )
            )
        
        answer=""
        placeholder=st.empty()

        for chunk in response:
            if isinstance(chunk,tuple):
                chunk=chunk[0]
            if chunk.text:
                answer+=chunk.text
                placeholder.markdown(answer)

    st.session_state.messages.append({
        "role":"assistant",
        "content":answer
    })