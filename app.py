from dotenv import load_dotenv
import os
from groq import Groq
import streamlit as st


load_dotenv()
api_key=os.getenv("GROQ_API_KEY")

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
client=Groq(api_key=api_key)

st.title("CHATBOT")
if st.button("New chat"):
    st.session_state.messages=[]
    st.rerun()
st.sidebar.title("Settings")

temperature=st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1
)

max_tokens=st.sidebar.slider(
    "Max Output Tokens",
    min_value=100,
    max_value=1000,
    value=500,
    step=100
)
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


    with st.chat_message("assistant"):
        response=client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role":"system",
                    "content":system_instruction
                },
                *st.session_state.messages
            ],
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True
        )
        
        answer=""
        placeholder=st.empty()

        for chunk in response:
            text=chunk.choices[0].delta.content

            if text:
                answer += text
                placeholder.markdown(answer)

    st.session_state.messages.append({
        "role":"assistant",
        "content":answer
    })