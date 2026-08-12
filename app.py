from dotenv import load_dotenv
import os
from google import genai
import streamlit as st

load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
#print(api_key)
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

    #save user msg
    st.session_state.messages.append({
        "role":"user",
        "content":user_prompt
    })

    #sending prompt to gemini
    response=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=user_prompt)
    
    answer=response.text

    #display response
    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append({
        "role":"assistant",
        "content":answer
    })